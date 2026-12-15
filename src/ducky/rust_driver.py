"""Rust grading support for ``.duckypack`` lessons.

Same shape as the Java path: reuse the runner's containment (timeouts,
output caps, process-group kills, rlimit bootstrap) and JUnit reporting.
The Rust-specific parts are finding ``rustc``, composing one file --
student entry source plus each teacher test file wrapped in a
``#[cfg(test)]`` module -- compiling it with ``rustc --test``, and
translating libtest's text output into the JUnit XML
``_parse_pytest_junit`` already reads.

Conventions for v1 Rust packs (deliberately narrow):

* Single entry file (from the manifest), no modules. The entry defines
  plain ``fn`` items (usually ``pub fn`` for parity with other languages'
  visibility habits) and must not define ``fn main`` -- ``rustc --test``
  supplies the harness main.
* Teacher test files contain only ``#[test]`` functions and small helpers
  -- no ``use`` statements of their own. The composed module wrapper adds
  ``use super::*;``. A helper assertion panics with the shared
  ``expected:<X> but was:<Y>`` message the parser reads.
* No diagnostic probe (JSON carries no Rust types), and the same
  no-report-no-pass gate as Java.

No cargo and no network: one ``rustc`` invocation, stdlib only.
"""

from __future__ import annotations

import os
import re
import shutil
import xml.sax.saxutils
from pathlib import Path

from .sandbox import SandboxPolicy, SandboxViolation

__all__ = [
    "find_rustc",
    "check_rust_code",
    "rust_policy_for",
    "compose_source",
    "defined_rust_names",
    "parse_missing_rust",
    "libtest_output_to_junit_xml",
]

_RUST_DENYLIST: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (re.compile(r"\bstd::process\b|::Command\s*::|\bCommand\s*::\s*new\s*\("), "rust_process_execution", "Running other programs (std::process) is not allowed in a lesson submission."),
    (re.compile(r"\bstd::fs\b|\bstd::net\b"), "rust_io", "Filesystem/network access (std::fs / std::net) is not allowed in a lesson submission."),
    (re.compile(r"\bunsafe\s*\{"), "rust_unsafe", "unsafe blocks are not allowed in a lesson submission."),
)


def find_rustc() -> Path | None:
    """Return the absolute path to ``rustc``, or ``None`` when unavailable.

    Prefers a real rustup toolchain binary over the ``~/.cargo/bin`` shim:
    grading runs with a scratch HOME, where the shim cannot locate its
    toolchain and dies with a usage error instead of compiling.
    """
    override = os.environ.get("DUCKY_RUSTC", "").strip()
    candidates: list[Path] = []
    if override:
        candidates.append(Path(override).expanduser())
    toolchains = sorted((Path.home() / ".rustup" / "toolchains").glob("*/bin/rustc"))
    toolchains.sort(key=lambda p: (0 if "stable" in str(p) else 1, str(p)))
    candidates.extend(toolchains)
    found = shutil.which("rustc")
    if found:
        candidates.append(Path(found))
    candidates.append(Path.home() / ".cargo" / "bin" / "rustc")
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    return None


def check_rust_code(source: str) -> None:
    """Reject process-execution, IO, and unsafe escapes in Rust source."""
    for pattern, rule, message in _RUST_DENYLIST:
        match = pattern.search(source or "")
        if match:
            line = (source[: match.start()].count("\n") + 1) if source else None
            raise SandboxViolation(rule, message, line=line)


def rust_policy_for(policy: SandboxPolicy) -> SandboxPolicy:
    """Derive the sandbox policy for a rustc compile/test pair (20s floor,
    same reasoning as Java/Go cold compiles; address-space cap off)."""
    from dataclasses import replace

    wall = max(20, int(policy.wall_seconds))
    return replace(
        policy,
        wall_seconds=wall,
        cpu_seconds=max(1, wall - 2),
        limit_address_space=False,
        max_processes=max(int(policy.max_processes), 64),
    )


def compose_source(entry_source: str, test_sources: list[str]) -> str:
    """Student entry source plus each teacher test file in its own module."""
    parts = [entry_source.rstrip(), ""]
    for index, source in enumerate(test_sources):
        parts.append(f"#[cfg(test)]\nmod ducky_tests_{index} {{\n    use super::*;\n")
        parts.append(source.rstrip())
        parts.append("}\n")
    return "\n".join(parts)


def defined_rust_names(source: str) -> list[str]:
    """Function names a Rust source defines (rename suggestions, best-effort)."""
    return re.findall(r"\bfn\s+([A-Za-z_]\w*)\s*(?:<[^>]*>)?\s*\(", source or "")


def parse_missing_rust(error_text: str) -> str | None:
    """Extract the missing function name from a rustc E0425/E0433 error."""
    text = error_text or ""
    match = re.search(r"cannot find (?:function|value|type)(?:\s+`[^`]*`)?\s*`([A-Za-z_]\w*)`", text)
    if match:
        return match.group(1)
    match = re.search(r"no ([A-Za-z_]\w*) in scope", text)
    return match.group(1) if match else None


_TEST_LINE = re.compile(r"^test\s+(\S+)\s+\.\.\.\s+(ok|FAILED|ignored)\s*$")
_PANIC_LINE = re.compile(r"panicked at .*?:\s*(.*)$")


def libtest_output_to_junit_xml(stdout: str) -> str | None:
    """Translate ``rustc --test`` binary output into JUnit XML text.

    Returns ``None`` when no test lines are present (a compile failure or
    an empty run), so the caller takes the no-tests/compile path.
    """
    results: dict[str, str] = {}
    order: list[str] = []
    panic_messages: dict[str, list[str]] = {}
    current_test: str | None = None
    for raw_line in (stdout or "").splitlines():
        line = raw_line.strip()
        match = _TEST_LINE.match(line)
        if match:
            name, outcome = match.group(1), match.group(2)
            if name not in results:
                order.append(name)
            results[name] = outcome
            current_test = None
            continue
        if line.startswith("---- ") and " stdout ----" in line:
            current_test = line[5:].split(" stdout ----")[0].strip()
            continue
        # Keep the whole captured section: the panic line alone lacks the
        # "left:/right:" payload the classifier needs for wrong values.
        if current_test:
            panic_messages.setdefault(current_test, []).append(line)
    if not results:
        return None

    def _esc(text: str) -> str:
        return xml.sax.saxutils.escape(text, {'"': "&quot;"})

    failures = sum(1 for a in results.values() if a == "FAILED")
    skipped = sum(1 for a in results.values() if a == "ignored")
    cases: list[str] = []
    for name in order:
        head = f'<testcase classname="ducky-rust" name="{_esc(name)}">'
        # libtest names are paths like ducky_tests_0::test_add; the leaf is
        # the student-facing name.
        leaf = name.rsplit("::", 1)[-1]
        head = f'<testcase classname="ducky-rust" name="{_esc(leaf)}">'
        outcome = results[name]
        if outcome == "ok":
            cases.append(head + "</testcase>")
        elif outcome == "ignored":
            cases.append(head + '<skipped message="ignored"></skipped></testcase>')
        else:
            captured = panic_messages.get(name)
            message = "\n".join(captured) if captured else "test failed"
            cases.append(
                head
                + f'<failure message="{_esc(message)}">{_esc(message)}</failure></testcase>'
            )
    total = len(results)
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<testsuites><testsuite name="ducky-rust" tests="{total}" failures="{failures}" '
        f'errors="0" skipped="{skipped}">' + "".join(cases) + "</testsuite></testsuites>\n"
    )
