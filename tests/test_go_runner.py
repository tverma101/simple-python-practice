"""Go pack grading: scratch module + `go test -json` through the report shape.

Skipped wholesale when Go is absent. Pins: correct passes, wrong logic
reports parsed expected/actual, a renamed function is function_not_found
with a rename suggestion, a syntax error is compile_error, os/exec is
rejected before running, and pack validation accepts Go packs.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ducky.diagnostics import classify_failure
from ducky.go_driver import find_go, parse_undefined
from ducky.pack import DuckyManifest, create_duckypack
from ducky.runner import run_from_dir, run_pack
from ducky.validator import validate_duckypack

pytestmark = pytest.mark.skipif(find_go() is None, reason="no Go toolchain on this machine")

STARTER = """package main

func addNumbers(a int, b int) int {
\treturn 0
}
"""

TESTS = """package main

import "testing"

func assertEq(t *testing.T, expected int, actual int) {
\tt.Helper()
\tif expected != actual {
\t\tt.Fatalf("expected:<%d> but was:<%d>", expected, actual)
\t}
}

func TestAddsTwoNumbers(t *testing.T) { assertEq(t, 5, addNumbers(2, 3)) }
func TestAddsZero(t *testing.T)        { assertEq(t, 8, addNumbers(0, 8)) }
func TestAddsNegative(t *testing.T)    { assertEq(t, -6, addNumbers(-2, -4)) }
"""


def _build_pack(root: Path) -> Path:
    starter = root / "starter"
    tests = root / "tests"
    starter.mkdir(parents=True)
    tests.mkdir(parents=True)
    (starter / "lesson01.go").write_text(STARTER)
    (tests / "lesson01_test.go").write_text(TESTS)
    (root / "INSTRUCTIONS.md").write_text("# Return Values\n")
    manifest = DuckyManifest(
        lesson_id="go_basics.lesson_01_return_values",
        title="Return Values (Go)",
        entry_file="lesson01.go",
        language="go",
        concept_tags=["functions", "return_vs_print"],
    )
    pack = root / "lesson.duckypack"
    create_duckypack(starter, tests, pack, manifest, source_dir=root)
    return pack


@pytest.fixture()
def pack(tmp_path: Path) -> Path:
    return _build_pack(tmp_path)


def _grade(root: Path, pack: Path, name: str, source: str):
    submission = root / f"{name}.go"
    submission.write_text(source)
    return run_pack(pack, student_file=submission)


def test_correct_submission_passes(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "right", STARTER.replace("return 0", "return a + b"))
    assert report.passed, report.failures
    assert report.tests_total == 3
    assert report.tests_passed == 3


def test_wrong_logic_reports_expected_and_actual(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "wrong", STARTER.replace("return 0", "return a - b"))
    assert not report.passed
    assert report.tests_failed == 3
    first = report.failures[0]
    assert first.diagnosis == "incorrect_logic"
    assert (first.expected, first.actual) == (5, -1)


def test_renamed_function_is_function_not_found_with_suggestion(pack: Path, tmp_path: Path) -> None:
    source = STARTER.replace("addNumbers", "addNumberz").replace("return 0", "return a + b")
    report = _grade(tmp_path, pack, "renamed", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "function_not_found"
    assert "Rename `addNumberz()`" in report.failures[0].error


def test_syntax_error_is_compile_error(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "broken", STARTER.replace("return 0", "return a + b\n\t_ ="))
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "compile_error"


def test_process_execution_is_rejected(pack: Path, tmp_path: Path) -> None:
    source = STARTER.replace("package main", 'package main\n\nimport "os/exec"\n\nvar _ = exec.Command')
    report = _grade(tmp_path, pack, "escaping", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "sandbox_violation"


def test_go_pack_validates(pack: Path) -> None:
    result = validate_duckypack(pack)
    assert result.ok, result.summary()


def test_run_from_dir_go(tmp_path: Path) -> None:
    lesson = tmp_path / "go_lesson"
    (lesson / "tests").mkdir(parents=True)
    (lesson / "lesson01.go").write_text(STARTER.replace("return 0", "return a + b"))
    (lesson / "tests" / "lesson01_test.go").write_text(TESTS)
    report = run_from_dir(lesson)
    assert report.passed, report.failures
    assert report.tests_passed == 3


def test_missing_go_is_a_report_not_a_crash(pack: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("ducky.go_driver.find_go", lambda: None)
    submission = tmp_path / "right.go"
    submission.write_text(STARTER.replace("return 0", "return a + b"))
    report = run_pack(pack, student_file=submission)
    assert not report.passed
    assert report.failures
    assert "Go is not installed" in report.failures[0].error


def test_classify_go_errors() -> None:
    missing = "./lesson01_test.go:12:3: undefined: addNumbers"
    assert classify_failure(error=missing) == "function_not_found"
    assert parse_undefined(missing) == "addNumbers"
    plain = "./lesson01.go:4:2: expected ';', found }"
    assert classify_failure(error=plain) == "compile_error"
