"""Go grading support for ``.duckypack`` lessons.

Same shape as the Java path: reuse the runner's containment (timeouts,
output caps, process-group kills, rlimit bootstrap) and JUnit reporting.
The Go-specific parts are finding the toolchain, copying the student's
``.go`` files and the teacher's ``*_test.go`` files into a scratch module,
running ``go test -json``, and translating its event stream into the
JUnit XML ``_parse_pytest_junit`` already reads.

Conventions for v1 Go packs (deliberately narrow):

* Everything is ``package main`` in one directory. The entry file (from
  the manifest) is the student's main source file; helper ``.go`` files
  beside it are carried along. No ``func main`` is needed -- ``go test``
  supplies one -- and lessons should not define one.
* Teacher tests are ``*_test.go`` files with ``func TestXxx(t *testing.T)``
  functions. A failure message follows the shared convention
  ``expected:<X> but was:<Y>`` (teacher helpers format it); the graded
  transcript comes from ``go test -json`` output events.
* No diagnostic probe (JSON carries no Go types), and the same
  no-report-no-pass gate as Java: an empty test run is never a pass.

No network: the scratch environment sets ``GOPROXY=off`` and a local
build cache under the scratch dir, so grading never downloads modules.
Lessons must use only the standard library.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import xml.sax.saxutils
from pathlib import Path

from .sandbox import SandboxPolicy, SandboxViolation

__all__ = [
    "find_go",
    "check_go_code",
    "go_policy_for",
    "go_scratch_env",
    "defined_go_names",
    "parse_undefined",
    "events_to_junit_xml",
]

_GO_DENYLIST: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (re.compile(r'"os/exec"'), "go_process_execution", "Running other programs (os/exec) is not allowed in a lesson submission."),
    (re.compile(r"\bsyscall\.Exec\b|\bsyscall\.ForkExec\b"), "go_process_execution", "Replacing the process (syscall.Exec) is not allowed in a lesson submission."),
    (re.compile(r"\bunsafe\."), "go_unsafe", "The unsafe package is not allowed in a lesson submission."),
    (re.compile(r'"plugin"'), "go_plugin_loading", "Loading plugins at runtime is not allowed in a lesson submission."),
)


def find_go() -> Path | None:
    """Return the absolute path to ``go``, or ``None`` when unavailable."""
    override = os.environ.get("DUCKY_GO", "").strip()
    candidates: list[Path] = []
    if override:
        candidates.append(Path(override).expanduser())
    found = shutil.which("go")
    if found:
        candidates.append(Path(found))
    candidates.append(Path("/usr/local/go/bin/go"))
    candidates.append(Path.home() / "go" / "bin" / "go")
    candidates.append(Path.home() / ".local" / "opt" / "go" / "bin" / "go")
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    return None


def check_go_code(source: str) -> None:
    """Reject process-execution and unsafe escapes in Go source."""
    for pattern, rule, message in _GO_DENYLIST:
        match = pattern.search(source or "")
        if match:
            line = (source[: match.start()].count("\n") + 1) if source else None
            raise SandboxViolation(rule, message, line=line)


def go_policy_for(policy: SandboxPolicy) -> SandboxPolicy:
    """Derive the sandbox policy for a Go build/test pair.

    A cold build cache makes the first ``go test`` cost seconds where
    CPython costs milliseconds, so the wall clock has a 20s floor (same
    reasoning as Java's javac), and address-space limiting is off because
    the Go toolchain's own VM footprint exceeds the Python path's cap.
    """
    from dataclasses import replace

    wall = max(20, int(policy.wall_seconds))
    return replace(
        policy,
        wall_seconds=wall,
        cpu_seconds=max(1, wall - 2),
        limit_address_space=False,
        max_processes=max(int(policy.max_processes), 64),
    )


def go_scratch_env(bootstrap_env: dict[str, str], scratch_dir: Path) -> dict[str, str]:
    """Sandbox env plus Go's cache/offline settings, rooted in scratch."""
    env = dict(bootstrap_env)
    env.update(
        {
            "GOCACHE": str(scratch_dir / "gocache"),
            "GOPATH": str(scratch_dir / "gopath"),
            "GOMODCACHE": str(scratch_dir / "gopath" / "pkg" / "mod"),
            "GOPROXY": "off",
            "GOFLAGS": "-mod=mod",
            "CGO_ENABLED": "0",
        }
    )
    return env


def defined_go_names(source: str) -> list[str]:
    """Function names a Go source defines (rename suggestions, best-effort)."""
    return re.findall(r"(?m)^func\s+(?:\([^)]*\)\s*)?([A-Za-z_]\w*)\s*\(", source or "")


def parse_undefined(error_text: str) -> str | None:
    """Extract the undefined identifier from a Go compiler error."""
    match = re.search(r"undefined:\s+([A-Za-z_]\w*)", error_text or "")
    return match.group(1) if match else None


def events_to_junit_xml(stdout: str) -> str | None:
    """Translate ``go test -json`` events into JUnit XML text.

    Returns ``None`` when the stream contains no test results at all
    (a build failure prints package-level output only), so the caller can
    take the compile-error path instead.
    """
    outputs: dict[str, list[str]] = {}
    results: dict[str, str] = {}
    order: list[str] = []
    for line in (stdout or "").splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            event = json.loads(line)
        except ValueError:
            continue
        test = event.get("Test")
        if not test:
            continue
        action = event.get("Action")
        if action == "output":
            outputs.setdefault(test, []).append(str(event.get("Output", "")))
        elif action in ("pass", "fail", "skip"):
            if test not in results:
                order.append(test)
            results[test] = action
    if not results:
        return None

    def _esc(text: str) -> str:
        return xml.sax.saxutils.escape(text, {'"': "&quot;"})

    failures = sum(1 for a in results.values() if a == "fail")
    errors = 0
    skipped = sum(1 for a in results.values() if a == "skip")
    cases: list[str] = []
    for name in order:
        head = f'<testcase classname="ducky-go" name="{_esc(name)}">'
        action = results[name]
        if action == "pass":
            cases.append(head + "</testcase>")
        elif action == "skip":
            cases.append(head + '<skipped message="skipped"></skipped></testcase>')
        else:
            # The failure detail is the test's own output, minus go test's
            # framing lines; the expected:<X> but was:<Y> convention inside
            # it is what parse_expected_actual reads.
            detail = "".join(outputs.get(name, [])).strip()
            message = _first_assertion_line(detail) or detail.splitlines()[0] if detail else "test failed"
            cases.append(
                head
                + f'<failure message="{_esc(message)}">{_esc(detail)}</failure></testcase>'
            )
    total = len(results)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<testsuites><testsuite name="ducky-go" tests="{total}" failures="{failures}" '
        f'errors="{errors}" skipped="{skipped}">' + "".join(cases) + "</testsuite></testsuites>\n"
    )


def _first_assertion_line(detail: str) -> str | None:
    for line in detail.splitlines():
        if "expected:<" in line:
            return line.strip()
    return None
