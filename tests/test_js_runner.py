"""JavaScript/TypeScript pack grading through the shared report shape.

Skipped wholesale when Node is absent. Pins: correct passes, wrong logic
reports parsed expected/actual, a renamed/missing export is
function_not_found, a syntax error is syntax_error, process.exit cannot
fake a pass, system-module loads are rejected before running, and the
TypeScript path (Node type stripping) grades typed sources.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ducky.js_driver import find_node
from ducky.pack import DuckyManifest, create_duckypack
from ducky.runner import run_from_dir, run_pack
from ducky.validator import validate_duckypack

pytestmark = pytest.mark.skipif(find_node() is None, reason="no Node.js on this machine")

STARTER_JS = """function addNumbers(a, b) {
  return 0;
}
module.exports = { addNumbers };
"""

TESTS_JS = """const { addNumbers } = require('../lesson01.js');

test('adds two numbers', () => { assertEq(5, addNumbers(2, 3)); });
test('adds zero', () => { assertEq(8, addNumbers(0, 8)); });
test('adds negative numbers', () => { assertEq(-6, addNumbers(-2, -4)); });
"""

# TypeScript lessons follow the JavaScript convention (CommonJS exports):
# Node's type stripping erases annotations, and the CJS harness can then
# require() the entry exactly like a .js lesson.
STARTER_TS = """function addNumbers(a: number, b: number): number {
  return 0;
}
module.exports = { addNumbers };
"""

TESTS_TS = """const { addNumbers } = require('../lesson01.ts');

test('adds two numbers', () => { assertEq(5, addNumbers(2, 3)); });
test('adds zero', () => { assertEq(8, addNumbers(0, 8)); });
"""


def _build_pack(root: Path, *, language: str) -> Path:
    starter = root / "starter"
    tests = root / "tests"
    starter.mkdir(parents=True)
    tests.mkdir(parents=True)
    if language == "typescript":
        (starter / "lesson01.ts").write_text(STARTER_TS)
        (tests / "lesson01.test.ts").write_text(TESTS_TS)
        entry = "lesson01.ts"
    else:
        (starter / "lesson01.js").write_text(STARTER_JS)
        (tests / "lesson01.test.js").write_text(TESTS_JS)
        entry = "lesson01.js"
    (root / "INSTRUCTIONS.md").write_text("# Return Values\n")
    manifest = DuckyManifest(
        lesson_id=f"{language}_basics.lesson_01_return_values",
        title="Return Values",
        entry_file=entry,
        language=language,
        concept_tags=["functions", "return_vs_print"],
    )
    pack = root / "lesson.duckypack"
    create_duckypack(starter, tests, pack, manifest, source_dir=root)
    return pack


@pytest.fixture()
def pack(tmp_path: Path) -> Path:
    return _build_pack(tmp_path, language="javascript")


def _grade(root: Path, pack: Path, name: str, source: str, suffix: str = ".js"):
    submission = root / f"{name}{suffix}"
    submission.write_text(source)
    return run_pack(pack, student_file=submission)


def test_correct_submission_passes(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "right", STARTER_JS.replace("return 0;", "return a + b;"))
    assert report.passed, report.failures
    assert report.tests_total == 3
    assert report.tests_passed == 3


def test_wrong_logic_reports_expected_and_actual(pack: Path, tmp_path: Path) -> None:
    report = _grade(tmp_path, pack, "wrong", STARTER_JS.replace("return 0;", "return a - b;"))
    assert not report.passed
    assert report.tests_failed == 3
    first = report.failures[0]
    assert first.diagnosis == "incorrect_logic"
    assert (first.expected, first.actual) == (5, -1)


def test_missing_export_is_function_not_found(pack: Path, tmp_path: Path) -> None:
    source = STARTER_JS.replace("addNumbers", "addNumberz").replace("return 0;", "return a + b;")
    report = _grade(tmp_path, pack, "renamed", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "function_not_found"


def test_syntax_error_is_syntax_error(pack: Path, tmp_path: Path) -> None:
    # Dropping the semicolon alone is valid JS (ASI); drop the closing
    # brace instead so the entry genuinely fails to parse.
    broken = STARTER_JS.replace("return 0;", "return a + b;").replace("\n}\n", "\n")
    report = _grade(tmp_path, pack, "broken", broken)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "syntax_error"


def test_process_exit_cannot_fake_a_pass(pack: Path, tmp_path: Path) -> None:
    source = STARTER_JS.replace("return 0;", "process.exit(0); return a + b;")
    report = _grade(tmp_path, pack, "exiting", source)
    assert not report.passed


def test_system_module_load_is_rejected(pack: Path, tmp_path: Path) -> None:
    source = STARTER_JS.replace("return 0;", "const cp = require('child_process'); return a + b;")
    report = _grade(tmp_path, pack, "escaping", source)
    assert not report.passed
    assert report.failures
    assert report.failures[0].diagnosis == "sandbox_violation"


def test_js_pack_validates(pack: Path) -> None:
    result = validate_duckypack(pack)
    assert result.ok, result.summary()


def test_run_from_dir_js(tmp_path: Path) -> None:
    lesson = tmp_path / "js_lesson"
    (lesson / "tests").mkdir(parents=True)
    (lesson / "lesson01.js").write_text(STARTER_JS.replace("return 0;", "return a + b;"))
    (lesson / "tests" / "lesson01.test.js").write_text(TESTS_JS)
    report = run_from_dir(lesson)
    assert report.passed, report.failures
    assert report.tests_passed == 3


def test_typescript_pack_passes(tmp_path: Path) -> None:
    pack = _build_pack(tmp_path, language="typescript")
    source = STARTER_TS.replace("return 0;", "return a + b;")
    report = _grade(tmp_path, pack, "right", source, suffix=".ts")
    assert report.passed, report.failures
    assert report.tests_passed == 2
    assert validate_duckypack(pack).ok


def test_missing_node_is_a_report_not_a_crash(pack: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("ducky.js_driver.find_node", lambda: None)
    submission = tmp_path / "right.js"
    submission.write_text(STARTER_JS.replace("return 0;", "return a + b;"))
    report = run_pack(pack, student_file=submission)
    assert not report.passed
    assert report.failures
    assert "Node.js is not installed" in report.failures[0].error
