"""Rust pack grading: composed file + `rustc --test` through the report shape.

Skipped wholesale when rustc is absent. Pins: correct passes, wrong logic
reports parsed expected/actual, a renamed function is function_not_found
with a rename suggestion, a syntax error is compile_error, std::process
is rejected before running, and pack validation accepts Rust packs.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ducky.diagnostics import classify_failure
from ducky.pack import DuckyManifest, create_duckypack
from ducky.runner import run_from_dir, run_pack
from ducky.rust_driver import find_rustc, parse_missing_rust
from ducky.validator import validate_duckypack

pytestmark = pytest.mark.skipif(find_rustc() is None, reason="no rustc on this machine")

STARTER = """pub fn add_numbers(a: i64, b: i64) -> i64 {
    0
}
"""

TESTS = """fn assert_eq_i64(expected: i64, actual: i64) {
    if expected != actual {
        panic!("expected:<{}> but was:<{}>", expected, actual);
    }
}

#[test]
fn test_adds_two_numbers() {
    assert_eq_i64(5, add_numbers(2, 3));
}

#[test]
fn test_adds_zero() {
    assert_eq_i64(8, add_numbers(0, 8));
}

#[test]
fn test_adds_negative_numbers() {
    assert_eq_i64(-6, add_numbers(-2, -4));
}
"""


def _build_pack(root: Path) -> Path:
    starter = root / "starter"
    tests = root / "tests"
    starter.mkdir(parents=True)
    tests.mkdir(parents=True)
    (starter / "lesson01.rs").write_text(STARTER)
    (tests / "lesson01_test.rs").write_text(TESTS)
    (root / "INSTRUCTIONS.md").write_text("# Return Values\n")
    manifest = DuckyManifest(
        lesson_id="rust_basics.lesson_01_return_values",
        title="Return Values (Rust)",
        entry_file="lesson01.rs",
        language="rust",
        concept_tags=["functions", "return_vs_print"],
    )
    pack = root / "lesson.duckypack"
    create_duckypack(starter, tests, pack, manifest, source_dir=root)
    return pack


@pytest.fixture()
def pack(tmp_path: Path) -> Path:
    return _build_pack(tmp_path)


def _grade(root: Path, pack: Path, name: str, source: str):
    submission = root / f"{name}.rs"
    submission.write_text(source)
    return run_pack(pack, student_file=submission)


def test_correct_submission_passes(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "right", STARTER.replace("    0\n", "    a + b\n"))
    assert report.passed, report.failures
    assert report.tests_total == 3
    assert report.tests_passed == 3


def test_wrong_logic_reports_expected_and_actual(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "wrong", STARTER.replace("    0\n", "    a - b\n"))
    assert not report.passed
    assert report.tests_failed == 3
    # libtest runs tests in parallel, so failure order is not definition
    # order; check the values by content instead of by position.
    assert all(f.diagnosis == "incorrect_logic" for f in report.failures)
    assert (5, -1) in {(f.expected, f.actual) for f in report.failures}


def test_renamed_function_is_function_not_found_with_suggestion(pack: Path, tmp_path: Path) -> None:
    source = STARTER.replace("add_numbers", "add_numberz").replace("    0\n", "    a + b\n")
    report = _grade(tmp_path, pack, "renamed", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "function_not_found"
    assert "Rename `add_numberz()`" in report.failures[0].error


def test_syntax_error_is_compile_error(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "broken", STARTER.replace("    0\n", "    a + b\n"))
    assert report.passed  # sanity: the repaired source compiles
    broken = STARTER.replace("-> i64 {", "-> i64 { let _ = a +;")
    report = _grade(tmp_path, pack, "broken2", broken)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "compile_error"


def test_process_execution_is_rejected(pack: Path, tmp_path: Path) -> None:
    source = STARTER.replace("    0\n", "    let _ = std::process::Command::new(\"ls\");\n    a + b\n")
    report = _grade(tmp_path, pack, "escaping", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "sandbox_violation"


def test_rust_pack_validates(pack: Path) -> None:
    result = validate_duckypack(pack)
    assert result.ok, result.summary()


def test_run_from_dir_rust(tmp_path: Path) -> None:
    lesson = tmp_path / "rust_lesson"
    (lesson / "tests").mkdir(parents=True)
    (lesson / "lesson01.rs").write_text(STARTER.replace("    0\n", "    a + b\n"))
    (lesson / "tests" / "lesson01_test.rs").write_text(TESTS)
    report = run_from_dir(lesson)
    assert report.passed, report.failures
    assert report.tests_passed == 3


def test_missing_rustc_is_a_report_not_a_crash(pack: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("ducky.rust_driver.find_rustc", lambda: None)
    submission = tmp_path / "right.rs"
    submission.write_text(STARTER.replace("    0\n", "    a + b\n"))
    report = run_pack(pack, student_file=submission)
    assert not report.passed
    assert report.failures
    assert "Rust is not installed" in report.failures[0].error


def test_classify_rust_errors() -> None:
    missing = "error[E0425]: cannot find function `add_numbers` in this scope"
    assert classify_failure(error=missing) == "function_not_found"
    assert parse_missing_rust(missing) == "add_numbers"
    plain = "error[E0308]: mismatched types\n --> lesson01.rs:2:5"
    assert classify_failure(error=plain) == "compile_error"
