"""Java grading support for ``.duckypack`` lessons.

Java lessons reuse the pack shape (``starter/`` + ``tests/`` + manifest) and
the runner's existing containment (``_run_command`` timeouts, output caps and
process-group kills, plus the rlimit bootstrap). What Java adds is only the
front and back ends: find a JDK, compile the student's sources together with
the teacher's test classes and a generated harness, run the harness, and read
the JUnit XML it writes with the same parser the pytest path already uses.

Conventions for v1 Java packs (deliberately narrow):

* Default package only. The entry file is ``<ClassName>.java`` containing
  ``class <ClassName>`` (``public`` is allowed but then the file stem must
  match, as javac requires).
* Teacher test classes are ``<Something>Test.java`` with
  ``public static void testXxx()`` methods. A test fails by throwing
  ``AssertionError``; the harness converts that to JUnit XML.
* There is no diagnostic probe for Java in v1: ``diagnostic_cases`` are
  ignored (JSON carries no Java types), and grading is compile + harness run
  plus the same "no report means no pass" quality gate the Python path uses,
  so ``System.exit(0)`` in student code cannot become a false pass.

No build tool and no vendored JUnit jar: ``javac`` plus reflection in the
generated harness keeps the project's stdlib-only, no-network ethos.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
from pathlib import Path

from .sandbox import SandboxPolicy, SandboxViolation

__all__ = [
    "find_jdk",
    "check_java_code",
    "java_policy_for",
    "harness_source",
    "defined_method_names",
    "parse_missing_method",
    "parse_expected_actual",
]

#: Patterns a student submission may not use. This is the Java analogue of the
#: Python AST layer-1 denylist: deliberately short, aimed at process execution
#: and class-loading escapes rather than at teaching code. ``System.exit`` is
#: intentionally absent -- the no-JUnit-report quality gate catches it, the
#: same way ``os._exit(0)`` is caught on the Python path.
_JAVA_DENYLIST: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (re.compile(r"Runtime\s*\.\s*getRuntime\s*\(\s*\)\s*\.\s*exec\b"), "java_process_execution", "Running other programs (Runtime.exec) is not allowed in a lesson submission."),
    (re.compile(r"\bProcessBuilder\b"), "java_process_execution", "Starting other programs (ProcessBuilder) is not allowed in a lesson submission."),
    (re.compile(r"sun\.misc\.Unsafe|\bUnsafe\b\s*\."), "java_unsafe", "sun.misc.Unsafe is not allowed in a lesson submission."),
    (re.compile(r"\bdefineClass\s*\("), "java_class_loading", "Defining classes at runtime (defineClass) is not allowed in a lesson submission."),
)


def find_jdk() -> tuple[Path, Path] | None:
    """Return ``(javac, java)`` absolute paths, or ``None`` if no JDK exists.

    Resolution order: ``JAVA_HOME``, macOS ``/usr/libexec/java_home``, then
    ``PATH`` (``javac`` and ``java`` must sit side by side). Absolute paths
    matter because the sandbox environment is rebuilt from scratch and does
    not carry ``JAVA_HOME`` through.
    """
    candidates: list[Path] = []
    java_home = os.environ.get("JAVA_HOME", "").strip()
    if java_home:
        candidates.append(Path(java_home) / "bin")
    if os.name == "posix" and Path("/usr/libexec/java_home").is_file():
        try:
            out = subprocess.run(
                ["/usr/libexec/java_home"], capture_output=True, text=True, timeout=10, check=False
            )
            home = out.stdout.strip()
            if home:
                candidates.append(Path(home) / "bin")
        except (OSError, subprocess.SubprocessError):
            pass
    javac_on_path = shutil.which("javac")
    if javac_on_path:
        candidates.append(Path(javac_on_path).resolve().parent)
    for bin_dir in candidates:
        javac = bin_dir / "javac"
        java = bin_dir / "java"
        if javac.is_file() and java.is_file():
            return javac, java
    return None


def check_java_code(source: str) -> None:
    """Reject process-execution and class-loading escapes in Java source.

    Raises :class:`~ducky.sandbox.SandboxViolation` so the runner can turn it
    into the same student-facing report shape as a Python layer-1 rejection.
    """
    for pattern, rule, message in _JAVA_DENYLIST:
        match = pattern.search(source or "")
        if match:
            line = (source[: match.start()].count("\n") + 1) if source else None
            raise SandboxViolation(rule, message, line=line)


def java_policy_for(policy: SandboxPolicy) -> SandboxPolicy:
    """Derive the sandbox policy for a Java compile/run pair.

    A cold ``javac`` plus JVM start costs seconds where CPython costs
    milliseconds, so the wall clock has a 20s floor. ``RLIMIT_AS`` (256 MB
    address space) would kill a JVM on Linux, so Java bounds its heap with
    ``-Xmx`` on the command line instead; and the JVM needs real threads, so
    the process cap is raised from the Python default of "no children".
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


def defined_method_names(source: str) -> list[str]:
    """Method names a Java source defines, best-effort via regex.

    Used only to suggest a rename when the tests call a method the student
    defined under a different name. Control-flow keywords that share the
    ``name(...)`` shape are excluded.
    """
    keywords = {"if", "for", "while", "switch", "catch", "return", "new", "super", "this"}
    names = re.findall(r"(?:static\s+[\w<>\[\], ?]+\s+|)([A-Za-z_]\w*)\s*\([^;{}]*\)\s*(?:throws[\w\s,]+)?\{", source or "")
    return [n for n in names if n not in keywords and n[0].islower() or (n not in keywords and "_" in n)]


def parse_missing_method(error_text: str) -> str | None:
    """Extract the missing method name from a javac ``cannot find symbol``."""
    match = re.search(r"symbol:\s+method\s+([A-Za-z_]\w*)\s*\(", error_text or "")
    return match.group(1) if match else None


def _parse_scalar(text: str) -> object:
    stripped = text.strip()
    if re.fullmatch(r"-?\d+", stripped):
        try:
            return int(stripped)
        except ValueError:
            return stripped
    if re.fullmatch(r"-?\d+\.\d+(?:[eE][+-]?\d+)?|-?\d+[eE][+-]?\d+", stripped):
        try:
            return float(stripped)
        except ValueError:
            return stripped
    if stripped == "true":
        return True
    if stripped == "false":
        return False
    if stripped == "null":
        return None
    return stripped


def parse_expected_actual(message: str) -> tuple[object, object]:
    """Parse ``expected:<X> but was:<Y>`` assertion text.

    Returns ``(None, None)`` when the shape is not present. X and Y are
    scalars in v1 (the harness's teacher helpers format them with
    ``String.valueOf``); anything richer stays a string, which
    ``classify_failure`` still handles as a value mismatch.
    """
    match = re.search(r"expected:<(.*?)>\s+but was:<(.*?)>", message or "", re.DOTALL)
    if match:
        return _parse_scalar(match.group(1)), _parse_scalar(match.group(2))
    # Rust assert_eq! panic shape:
    #     assertion `left == right` failed
    #       left: <actual>
    #      right: <expected>
    rust = re.search(r"(?m)^\s*left:\s*(.+?)\s*\n\s*right:\s*(.+?)\s*$", message or "")
    if rust:
        return _parse_scalar(rust.group(2).strip()), _parse_scalar(rust.group(1).strip())
    return None, None


_HARNESS_TEMPLATE = """\
import java.io.IOException;
import java.lang.reflect.InvocationTargetException;
import java.lang.reflect.Method;
import java.lang.reflect.Modifier;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.Comparator;

public class DuckyHarness {
    private static String esc(String s) {
        if (s == null) return "";
        return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
                .replace("\\"", "&quot;");
    }

    public static void main(String[] args) throws IOException {
        String[] classes = {__CLASS_NAMES__};
        int total = 0;
        int failures = 0;
        int errors = 0;
        StringBuilder body = new StringBuilder();
        for (String cn : classes) {
            Class<?> cls;
            try {
                cls = Class.forName(cn);
            } catch (Throwable t) {
                total++;
                errors++;
                body.append("<testcase classname=\\"").append(esc(cn))
                    .append("\\" name=\\"class-load\\"><error message=\\"")
                    .append(esc(t.toString()))
                    .append("\\"></error></testcase>");
                continue;
            }
            Method[] methods = cls.getDeclaredMethods();
            Arrays.sort(methods, Comparator.comparing(Method::getName));
            for (Method m : methods) {
                if (!m.getName().startsWith("test") || m.getParameterCount() != 0
                        || !Modifier.isStatic(m.getModifiers())) {
                    continue;
                }
                total++;
                String head = "<testcase classname=\\"" + esc(cn) + "\\" name=\\""
                        + esc(m.getName()) + "\\">";
                try {
                    m.setAccessible(true);
                    m.invoke(null);
                    body.append(head).append("</testcase>");
                } catch (InvocationTargetException e) {
                    Throwable cause = e.getCause() == null ? e : e.getCause();
                    String msg = cause instanceof AssertionError
                            ? "AssertionError: " + String.valueOf(cause.getMessage())
                            : cause.toString();
                    if (cause instanceof AssertionError) {
                        failures++;
                        body.append(head).append("<failure message=\\"")
                            .append(esc(msg)).append("\\">")
                            .append(esc(msg)).append("</failure></testcase>");
                    } else {
                        errors++;
                        body.append(head).append("<error message=\\"")
                            .append(esc(msg)).append("\\">")
                            .append(esc(msg)).append("</error></testcase>");
                    }
                } catch (Throwable t) {
                    errors++;
                    body.append(head).append("<error message=\\"")
                        .append(esc(t.toString())).append("\\"></error></testcase>");
                }
            }
        }
        String xml = "<?xml version=\\"1.0\\" encoding=\\"UTF-8\\"?>\\n"
                + "<testsuites><testsuite name=\\"ducky-java\\" tests=\\"" + total
                + "\\" failures=\\"" + failures + "\\" errors=\\"" + errors
                + "\\" skipped=\\"0\\">" + body + "</testsuite></testsuites>\\n";
        Files.writeString(Path.of(args[0]), xml);
    }
}
"""


def harness_source(test_class_names: list[str]) -> str:
    """Generated harness main class source for the given teacher test classes."""
    names = ", ".join('"' + re.sub(r"[^A-Za-z0-9_.$]", "", n) + '"' for n in test_class_names)
    return _HARNESS_TEMPLATE.replace("__CLASS_NAMES__", names)
