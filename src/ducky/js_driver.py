"""JavaScript / TypeScript grading support for ``.duckypack`` lessons.

Same shape as the Java path: reuse the runner's containment (timeouts,
output caps, process-group kills, rlimit bootstrap) and JUnit reporting;
only the front and back ends are new. A generated harness loads the
student's entry module and the teacher's test files, runs the registered
tests, and writes JUnit XML that ``_parse_pytest_junit`` already reads.

Conventions for v1 JS/TS packs:

* JavaScript entry files are ``.js`` (CommonJS: ``module.exports = {...}``
  or individual ``exports.foo = ...``). TypeScript entries are ``.ts``
  using erasable syntax only (no enums/namespaces/parameter properties):
  Node's built-in type stripping runs them without a compile step, so
  type errors are not graded in v1 -- runtime behaviour is.
* Teacher test files call the globals the harness provides before loading
  anything: ``test(name, fn)`` registers a test, ``assertEq(expected,
  actual)`` deep-compares via JSON and throws
  ``expected:<X> but was:<Y>`` on mismatch, plus ``assertTrue`` /
  ``assertFalse`` / ``assertNull``. Test bodies may be async.
* No diagnostic probe (JSON carries no JS values), and the same
  no-report-no-pass gate as Java: ``process.exit(0)`` in student code
  kills the harness before it writes XML, which reads as a failure.
"""

from __future__ import annotations

import os
import re
import shutil
from pathlib import Path

from .sandbox import SandboxPolicy, SandboxViolation

__all__ = [
    "find_node",
    "check_js_code",
    "js_policy_for",
    "harness_source",
    "defined_js_names",
    "parse_missing_js",
]

#: Modules a lesson submission may not load, and code-generation escapes.
#: ``process.exit`` is intentionally absent: the no-report gate catches it,
#: the same way ``System.exit`` is caught on the Java path.
_JS_DENYLIST: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (
        re.compile(r"\brequire\s*\(\s*['\"](?:node:)?(?:fs|child_process|net|http|https|os|worker_threads|cluster|dgram|tls)['\"]\s*\)"),
        "js_io_or_process",
        "Loading Node system modules (fs, child_process, net, ...) is not allowed in a lesson submission.",
    ),
    (
        re.compile(r"\bimport\s+(?:[^'\"]*?\s+from\s+)?['\"](?:node:)?(?:fs|child_process|net|http|https|os|worker_threads|cluster|dgram|tls)['\"]"),
        "js_io_or_process",
        "Loading Node system modules (fs, child_process, net, ...) is not allowed in a lesson submission.",
    ),
    (re.compile(r"\beval\s*\("), "js_eval", "eval() is not allowed in a lesson submission."),
    (re.compile(r"\bnew\s+Function\s*\("), "js_eval", "Constructing functions from strings is not allowed in a lesson submission."),
)


def find_node() -> Path | None:
    """Return the absolute path to ``node``, or ``None`` when unavailable.

    ``DUCKY_NODE`` overrides; otherwise ``PATH``. Absolute paths matter
    because the sandbox environment is rebuilt from scratch.
    """
    override = os.environ.get("DUCKY_NODE", "").strip()
    if override:
        candidate = Path(override).expanduser()
        return candidate if candidate.is_file() else None
    found = shutil.which("node")
    return Path(found).resolve() if found else None


def check_js_code(source: str) -> None:
    """Reject system-module loads and code-generation escapes in JS/TS source.

    Raises :class:`~ducky.sandbox.SandboxViolation` so the runner turns it
    into the same student-facing report shape as other layer-1 rejections.
    """
    for pattern, rule, message in _JS_DENYLIST:
        match = pattern.search(source or "")
        if match:
            line = (source[: match.start()].count("\n") + 1) if source else None
            raise SandboxViolation(rule, message, line=line)


def js_policy_for(policy: SandboxPolicy) -> SandboxPolicy:
    """Derive the sandbox policy for a Node grading run.

    Node's virtual-address footprint exceeds the Python path's 256 MB
    ``RLIMIT_AS``, so address-space limiting is off (the wall clock and
    output caps still bound the run); its thread pool wants a process cap
    above the Python default of zero children.
    """
    from dataclasses import replace

    wall = max(10, int(policy.wall_seconds))
    return replace(
        policy,
        wall_seconds=wall,
        cpu_seconds=max(1, wall - 2),
        limit_address_space=False,
        max_processes=max(int(policy.max_processes), 32),
    )


def defined_js_names(source: str) -> list[str]:
    """Function/export names a JS/TS source defines, best-effort via regex.

    Used only to suggest a rename when tests call a name the student
    defined under a different one (mirrors the Java driver's helper).
    """
    text = source or ""
    names: set[str] = set()
    names.update(re.findall(r"\bfunction\s+([A-Za-z_$][\w$]*)", text))
    names.update(re.findall(r"\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*(?::[^=]+)?=", text))
    names.update(re.findall(r"\bexports\.([A-Za-z_$][\w$]*)\s*=", text))
    for block in re.findall(r"\bmodule\.exports\s*=\s*\{([^}]*)\}", text, flags=re.DOTALL):
        for part in block.split(","):
            name = part.split(":")[0].strip().strip("'\"")
            if name:
                names.add(name)
    names.update(re.findall(r"\bexport\s+(?:async\s+)?function\s+([A-Za-z_$][\w$]*)", text))
    names.update(re.findall(r"\bexport\s+(?:const|let|var)\s+([A-Za-z_$][\w$]*)", text))
    keywords = {"if", "for", "while", "switch", "catch", "return", "function", "await", "yield"}
    return sorted(n for n in names if n and re.fullmatch(r"[A-Za-z_$][\w$]*", n) and n not in keywords)


def parse_missing_js(error_text: str) -> str | None:
    """Extract a missing callable name from a Node runtime error."""
    text = error_text or ""
    match = re.search(r"\b([A-Za-z_$][\w$]*)\s+is not a function\b", text)
    if match:
        return match.group(1)
    match = re.search(r"ReferenceError:\s+([A-Za-z_$][\w$]*)\s+is not defined", text)
    if match:
        return match.group(1)
    return None


_HARNESS_SOURCE = """\
const fs = require('fs');
const path = require('path');

const registered = [];
globalThis.test = (name, fn) => { registered.push({ name: String(name), fn }); };

function fmt(v) {
  if (typeof v === 'string') return v;
  try {
    const s = JSON.stringify(v);
    return s === undefined ? String(v) : s;
  } catch (e) {
    return String(v);
  }
}
function deepEq(a, b) {
  return JSON.stringify(a) === JSON.stringify(b);
}
globalThis.assertEq = (expected, actual) => {
  if (!deepEq(actual, expected)) {
    throw new Error('expected:<' + fmt(expected) + '> but was:<' + fmt(actual) + '>');
  }
};
globalThis.assertTrue = (actual) => {
  if (actual !== true) throw new Error('expected:<true> but was:<' + fmt(actual) + '>');
};
globalThis.assertFalse = (actual) => {
  if (actual !== false) throw new Error('expected:<false> but was:<' + fmt(actual) + '>');
};
globalThis.assertNull = (actual) => {
  if (actual !== null && actual !== undefined) {
    throw new Error('expected:<null> but was:<' + fmt(actual) + '>');
  }
};

function esc(s) {
  return String(s == null ? '' : s)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

async function main() {
  const xmlPath = process.argv[2];
  const entry = process.argv[3];
  const testFiles = process.argv.slice(4);
  // Load the student entry first so a syntax/top-level error is reported
  // against student code, then the teacher tests (which register cases).
  require(path.resolve(entry));
  for (const f of testFiles) require(path.resolve(f));

  let failures = 0;
  let errors = 0;
  let body = '';
  for (const { name, fn } of registered) {
    const head = '<testcase classname="ducky" name="' + esc(name) + '">';
    try {
      await fn();
      body += head + '</testcase>';
    } catch (e) {
      const msg = (e && e.message) ? String(e.message) : String(e);
      const isAssert = msg.indexOf('expected:<') === 0;
      if (isAssert) {
        failures++;
        body += head + '<failure message="' + esc(msg) + '">' + esc(msg) + '</failure></testcase>';
      } else {
        errors++;
        body += head + '<error message="' + esc(msg) + '">' + esc(msg) + '</error></testcase>';
      }
    }
  }
  const xml = '<?xml version="1.0" encoding="UTF-8"?>\\n'
    + '<testsuites><testsuite name="ducky-js" tests="' + registered.length
    + '" failures="' + failures + '" errors="' + errors
    + '" skipped="0">' + body + '</testsuite></testsuites>\\n';
  fs.writeFileSync(xmlPath, xml);
}

main().catch((e) => {
  console.error(e && e.stack ? e.stack : String(e));
  process.exitCode = 1;
});
"""


def harness_source() -> str:
    """Generated JS harness: registers globals, loads entry + tests, writes JUnit XML."""
    return _HARNESS_SOURCE
