"""Regression tests for the verified-bug fix batch (probe, sandbox, pack caps).

Each test names the defect it guards. The probes/sandbox cases were
demonstrated failing against the old code before the fix (audit repros,
2026-12): a forged probe payload passed, `io.open` bypassed the AST filter,
a dead probe read as "no diagnostic cases", and a zip bomb member count was
unbounded.
"""

from __future__ import annotations

import io as _io
import zipfile
from pathlib import Path

import pytest

from ducky import pack as pack_module
from ducky.diagnostics import classify_failure
from ducky.pack import DuckyManifest, create_duckypack
from ducky.sandbox import SandboxViolation, check_student_code, truncate_output

# ── Sandbox: indirect equivalents of blocked builtins ──────────────────


@pytest.mark.parametrize(
    "module",
    ["io", "operator", "gzip", "bz2", "lzma", "tarfile", "zipfile", "sqlite3", "dbm", "configparser", "logging"],
)
def test_sandbox_blocks_indirect_equivalent_imports(module: str) -> None:
    with pytest.raises(SandboxViolation):
        check_student_code(f"import {module}")


def test_sandbox_blocks_blocked_name_as_attribute() -> None:
    # io.open(...) spelled the blocked builtin as an attribute; the Name
    # check could not see it.
    with pytest.raises(SandboxViolation):
        check_student_code("handle = thing.open('data.txt')")


def test_sandbox_blocks_format_string_dunder_access() -> None:
    with pytest.raises(SandboxViolation):
        check_student_code("text = '{0.__class__.__mro__}'.format(1)")


def test_sandbox_allows_plain_format_specs() -> None:
    check_student_code("text = '{:.2f} and {}'.format(1.234, 'x')")


def test_truncate_output_never_exceeds_limit() -> None:
    text, truncated = truncate_output("x" * 500, 10)
    assert truncated is True
    assert len(text) <= 10


# ── Pack: lesson_id path safety, zip caps, explicit quizzes path ───────


@pytest.mark.parametrize("bad_id", ["../evil", ".hidden", "a/b", "..", "."])
def test_manifest_rejects_path_like_lesson_ids(bad_id: str) -> None:
    with pytest.raises(ValueError):
        DuckyManifest(lesson_id=bad_id, title="T", entry_file="main.py")


@pytest.mark.parametrize("good_id", ["lesson_01", "python_basics.lesson_01", "a-b.c_d9"])
def test_manifest_accepts_normal_lesson_ids(good_id: str) -> None:
    manifest = DuckyManifest(lesson_id=good_id, title="T", entry_file="main.py")
    assert manifest.lesson_id == good_id


def test_safe_extract_rejects_too_many_members(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(pack_module, "MAX_PACK_MEMBERS", 3)
    buffer = _io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zf:
        for i in range(5):
            zf.writestr(f"starter/f{i}.py", "x = 1\n")
    buffer.seek(0)
    with zipfile.ZipFile(buffer) as zf:
        with pytest.raises(ValueError, match="too many files"):
            pack_module._safe_extract(zf, tmp_path / "out")


def test_safe_extract_rejects_oversized_expansion(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(pack_module, "MAX_PACK_UNCOMPRESSED_BYTES", 10)
    buffer = _io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as zf:
        zf.writestr("starter/big.py", "x = " + "1" * 100 + "\n")
    buffer.seek(0)
    with zipfile.ZipFile(buffer) as zf:
        with pytest.raises(ValueError, match="limit"):
            pack_module._safe_extract(zf, tmp_path / "out")


def test_create_duckypack_missing_explicit_quizzes_raises(tmp_path: Path) -> None:
    starter = tmp_path / "starter"
    starter.mkdir()
    (starter / "main.py").write_text("def f():\n    return 1\n")
    tests = tmp_path / "tests"
    tests.mkdir()
    (tests / "test_main.py").write_text("from main import f\n\ndef test_f():\n    assert f() == 1\n")
    manifest = DuckyManifest(lesson_id="lesson_01", title="T", entry_file="main.py")
    with pytest.raises(FileNotFoundError):
        create_duckypack(starter, tests, tmp_path / "out.duckypack", manifest, quizzes_path=tmp_path / "nope.json")


# ── Probe payload: last block wins, count/name validation ──────────────


def test_parse_probe_payload_last_block_wins() -> None:
    from ducky.runner import _parse_probe_payload

    forged = 'DUCKY_PROBE_START\n[{"name": "case1", "actual": 999}]\nDUCKY_PROBE_END'
    real = 'DUCKY_PROBE_START\n[{"name": "case1", "actual": 5.0}]\nDUCKY_PROBE_END'
    cases = [{"name": "case1", "function_name": "half", "expected": 5.0}]
    parsed = _parse_probe_payload(f"{forged}\nnoise\n{real}", cases)
    assert parsed == [{"name": "case1", "actual": 5.0}]


def test_parse_probe_payload_rejects_wrong_count_and_names() -> None:
    from ducky.runner import _parse_probe_payload

    cases = [{"name": "case1", "function_name": "half", "expected": 5.0}]
    assert _parse_probe_payload('DUCKY_PROBE_START\n[]\nDUCKY_PROBE_END', cases) is None
    assert _parse_probe_payload('DUCKY_PROBE_START\n[{"name": "other"}]\nDUCKY_PROBE_END', cases) is None
    assert _parse_probe_payload("no sentinel at all", cases) is None


def test_probe_failure_records_cover_every_case() -> None:
    from ducky.runner import _probe_failure_records

    cases = [
        {"name": "c1", "function_name": "f", "expected": 1},
        {"name": "c2", "function_name": "g", "expected": 2},
    ]
    records = _probe_failure_records(cases, "RuntimeError: boom")
    assert [r["name"] for r in records] == ["c1", "c2"]
    assert all(r["error"] == "RuntimeError: boom" for r in records)


# ── Diagnostics: markers in student stdout are not a syntax error ──────


def test_diagnostics_stdout_syntax_word_is_not_syntax_error() -> None:
    result = classify_failure(
        expected=3,
        actual=4,
        stdout="SyntaxError",
        error="",
        student_code="def f():\n    return 4\n",
    )
    assert result != "syntax_error"


def test_diagnostics_real_syntax_error_still_classified() -> None:
    result = classify_failure(
        expected=3,
        actual=None,
        stdout="",
        error="SyntaxError: invalid syntax (solution.py, line 2)",
        student_code="def f()\n    return 3\n",
    )
    assert result == "syntax_error"


# ── Web audit fixes ────────────────────────────────────────────────────


def test_samples_only_grading_never_sees_hidden_cases(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Bug: the spec proxy was built before hidden cases were stripped, so
    "Run samples" graded (and counted) the hidden cases too."""
    import dataclasses
    from types import SimpleNamespace

    from ducky import routes
    from ducky.webapp import WebApp

    @dataclasses.dataclass
    class FakeSpec:
        slug: str
        test_cases: list

    spec = FakeSpec(
        slug="p1",
        test_cases=[
            SimpleNamespace(is_hidden=False),
            SimpleNamespace(is_hidden=False),
            SimpleNamespace(is_hidden=True),
            SimpleNamespace(is_hidden=True),
        ],
    )
    captured: dict[str, int] = {}

    def fake_verify(submitted, policy=None):
        captured["n"] = len(submitted.test_cases)
        raise RuntimeError("captured")

    monkeypatch.setattr(routes, "verify_problem", fake_verify)
    app = WebApp(static_root=tmp_path)
    with pytest.raises(RuntimeError, match="captured"):
        routes._grade(app, spec, "x = 1", samples_only=True)
    assert captured["n"] == 2


def test_session_expires_server_side(tmp_path: Path) -> None:
    import time

    from ducky.webapp import WebApp

    app = WebApp(static_root=tmp_path)
    token = app.start_session({"id": 1})
    assert app.session_for(token) is not None
    # Backdate beyond the 24h server-side lifetime (cookie Max-Age alone
    # never stopped a replayed token authenticating).
    app._sessions[token]["created"] = time.monotonic() - 25 * 3600
    assert app.session_for(token) is None
    assert token not in app._sessions  # evicted, not just refused


def test_cross_origin_mutation_is_refused(tmp_path: Path) -> None:
    from ducky.webapp import Request, WebApp

    app = WebApp(static_root=tmp_path)
    request = Request(
        method="POST",
        path="/api/sign-in",
        query={},
        headers={"host": "127.0.0.1:8765", "origin": "https://evil.example"},
        body=b"{}",
        client_ip="127.0.0.1",
    )
    assert app.handle(request).status == 403


def test_head_response_keeps_connection_in_sync(tmp_path: Path) -> None:
    import http.client

    from ducky.webapp import Response, Router, WebApp, serve

    router = Router()
    router.add("GET", "/api/health", lambda req: Response.json({"ok": True}))
    app = WebApp(router=router, static_root=tmp_path)
    server = serve(app, host="127.0.0.1", port=0)
    port = server.server_address[1]
    try:
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
        conn.request("HEAD", "/api/health")
        head = conn.getresponse()
        assert head.status == 200
        assert head.read() == b""  # no body bytes on a HEAD response
        # Same keep-alive connection: must still parse as a fresh response.
        conn.request("GET", "/api/health")
        got = conn.getresponse()
        assert got.status == 200
        assert b'"ok": true' in got.read()
        conn.close()
    finally:
        server.shutdown()
        server.server_close()


def test_include_renders_fragment_without_layout() -> None:
    from ducky.webtemplate import render_fragment

    out = render_fragment('A{% include "index.html" %}B', {})
    assert out.startswith("A")
    assert "Browse problems" in out
    assert "<html" not in out  # fragment, not a layout-wrapped page


def test_first_last_filters_tolerate_missing_values() -> None:
    from ducky.webtemplate import render_fragment

    assert render_fragment("{{ x|first }}|{{ x|last }}", {}) == "|"
    assert render_fragment("{{ x|first }}", {"x": [3, 4]}) == "3"
    assert render_fragment("{{ x|last }}", {"x": [3, 4]}) == "4"
