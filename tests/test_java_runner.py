"""Java pack grading: compile + harness run through the shared report shape.

Skipped wholesale when no JDK is present, mirroring how the suite treats
other optional toolchains. The behaviours pinned here are the ones that make
Java grading safe to ship: a correct submission passes, wrong logic reports
parsed expected/actual, a renamed method is function_not_found (not a crash),
a compile error is compile_error, System.exit cannot fake a pass, and
process execution is rejected before anything runs.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ducky.diagnostics import classify_failure
from ducky.java_driver import find_jdk, parse_expected_actual, parse_missing_method
from ducky.pack import DuckyManifest, create_duckypack
from ducky.runner import _virtual_manifest_for_dir, run_from_dir, run_pack
from ducky.validator import validate_duckypack

pytestmark = pytest.mark.skipif(find_jdk() is None, reason="no JDK (javac/java) on this machine")

STARTER = """public class Lesson01 {
    // Replace this with your solution.
    public static int addNumbers(int a, int b) {
        return 0;
    }
}
"""

TESTS = """public class Lesson01Test {
    static void assertEq(int expected, int actual) {
        if (expected != actual) {
            throw new AssertionError("expected:<" + expected + "> but was:<" + actual + ">");
        }
    }
    public static void testAddsTwoNumbers() { assertEq(5, Lesson01.addNumbers(2, 3)); }
    public static void testAddsZero() { assertEq(8, Lesson01.addNumbers(0, 8)); }
    public static void testAddsNegativeNumbers() { assertEq(-6, Lesson01.addNumbers(-2, -4)); }
}
"""


def _build_pack(root: Path) -> Path:
    starter = root / "starter"
    tests = root / "tests"
    starter.mkdir(parents=True)
    tests.mkdir(parents=True)
    (starter / "Lesson01.java").write_text(STARTER)
    (tests / "Lesson01Test.java").write_text(TESTS)
    (root / "INSTRUCTIONS.md").write_text("# Return Values\n")
    manifest = DuckyManifest(
        lesson_id="java_basics.lesson_01_return_values",
        title="Return Values (Java)",
        entry_file="Lesson01.java",
        language="java",
        concept_tags=["methods", "return_vs_print"],
    )
    pack = root / "lesson.duckypack"
    create_duckypack(starter, tests, pack, manifest, source_dir=root)
    return pack


def _grade(root: Path, pack: Path, name: str, source: str):
    submission = root / f"{name}.java"
    submission.write_text(source)
    return run_pack(pack, student_file=submission)


@pytest.fixture()
def pack(tmp_path: Path) -> Path:
    return _build_pack(tmp_path)


def test_correct_submission_passes(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "right", STARTER.replace("return 0;", "return a + b;"))
    assert report.passed
    assert report.tests_total == 3
    assert report.tests_passed == 3
    assert report.tests_failed == 0


def test_wrong_logic_reports_expected_and_actual(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "wrong", STARTER.replace("return 0;", "return a - b;"))
    assert not report.passed
    assert report.tests_failed == 3
    assert report.failures
    first = report.failures[0]
    assert first.diagnosis == "incorrect_logic"
    assert first.expected is not None and first.actual is not None
    assert first.expected != first.actual


def test_renamed_method_is_function_not_found_with_suggestion(pack: Path, tmp_path: Path) -> None:
    source = STARTER.replace("addNumbers", "addNumberz").replace("return 0;", "return a + b;")
    report = _grade(tmp_path, pack, "renamed", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "function_not_found"
    assert "Rename `addNumberz()`" in report.failures[0].error


def test_syntax_error_is_compile_error(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "broken", STARTER.replace("return 0;", "return a + b"))
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "compile_error"


def test_system_exit_cannot_fake_a_pass(pack: Path, tmp_path: Path) -> None:
    source = STARTER.replace("return 0;", "System.exit(0); return a + b;")
    report = _grade(tmp_path, pack, "exiting", source)
    assert not report.passed


def test_process_execution_is_rejected_before_running(pack: Path, tmp_path: Path) -> None:
    source = STARTER.replace("return 0;", 'Runtime.getRuntime().exec("ls"); return a + b;')
    report = _grade(tmp_path, pack, "escaping", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "sandbox_violation"


def test_java_pack_validates(pack: Path) -> None:
    result = validate_duckypack(pack)
    assert result.ok, result.summary()


def test_run_from_dir_java(tmp_path: Path) -> None:
    lesson = tmp_path / "java_lesson"
    (lesson / "tests").mkdir(parents=True)
    (lesson / "Lesson01.java").write_text(STARTER.replace("return 0;", "return a + b;"))
    (lesson / "tests" / "Lesson01Test.java").write_text(TESTS)
    report = run_from_dir(lesson)
    assert report.passed
    assert report.tests_passed == 3


def test_missing_jdk_is_a_report_not_a_crash(pack: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("ducky.java_driver.find_jdk", lambda: None)
    # _run_java_grading imports find_jdk from the driver at call time.
    submission = tmp_path / "right.java"
    submission.write_text(STARTER.replace("return 0;", "return a + b;"))
    report = run_pack(pack, student_file=submission)
    assert not report.passed
    assert report.failures
    assert "Java is not installed" in report.failures[0].error


def test_classify_javac_errors() -> None:
    missing = "Lesson01Test.java:5: error: cannot find symbol\n  symbol:   method addNumbers(int,int)"
    assert classify_failure(error=missing) == "function_not_found"
    assert parse_missing_method(missing) == "addNumbers"
    plain = "Lesson01.java:4: error: ';' expected"
    assert classify_failure(error=plain) == "compile_error"
    assert classify_failure(error="java.lang.ArithmeticException: / by zero") == "division_by_zero"
    assert parse_expected_actual("AssertionError: expected:<5> but was:<4>") == (5, 4)


def test_virtual_manifest_for_dir_constructs() -> None:
    # Regression: both branches omitted the required entry_file, so a
    # sandbox rejection inside run_from_dir raised TypeError instead of
    # returning the usual failed report.
    manifest = _virtual_manifest_for_dir(Path("/tmp/some-lesson"))
    assert manifest.entry_file == "solution.py"
    assert manifest.lesson_id == "some-lesson"


def test_run_from_dir_sandbox_violation_returns_report(tmp_path: Path) -> None:
    lesson = tmp_path / "evil_lesson"
    (lesson / "tests").mkdir(parents=True)
    (lesson / "solution.py").write_text("import os\n\ndef f():\n    return os.getcwd()\n")
    (lesson / "tests" / "test_solution.py").write_text("from solution import f\n\ndef test_f():\n    assert f()\n")
    report = run_from_dir(lesson)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "sandbox_violation"
