# Content layout: assignments by language and track

Lessons live under `assignments/`, organized by language, then track:

```
assignments/
  python/
    basics/01_return_values/ 02_conditionals/ 03_grade_calculator/
    dsa/01_binary_search/ ... 08_sorting_basics/
  java/
    basics/01_return_values/
    dsa/01_binary_search/ ... 08_sorting_basics/
  javascript/ typescript/ go/ rust/
    basics/01_return_values/ 02_conditionals/ 03_grade_calculator/
    dsa/01_binary_search/ ... 08_sorting_basics/
    architecture/01_<showcase>/
```

Per-language grading drivers and lesson conventions:
`docs/LANGUAGES.md`.

The top-level `quizzes/` folder is separate and stays flat.

## Lesson anatomy

Each lesson directory `<NN>_<slug>/` contains:

| Path | Purpose |
|---|---|
| `manifest.json` | Pack metadata (see below) |
| `INSTRUCTIONS.md` | What to build, signatures, examples, constraints |
| `starter/<entry_file>` | Code the student starts from |
| `tests/` | Teacher tests (`test_*.py`, `*Test.java`, `*.test.js`/`*.test.ts`, `*_test.go`, `*_test.rs`) |
| `_solution/<entry_file>` | Reference solution. Teacher-only; never shipped to students |
| `quizzes.json` | Optional lesson quiz (Python lessons carry one) |

## Manifest

```json
{
  "pack_version": "1.0",
  "lesson_id": "python_dsa.lesson_01_binary_search",
  "title": "Binary Search",
  "language": "python",
  "track": "dsa",
  "prerequisites": [],
  "entry_file": "binary_search.py",
  "test_command": "python -m pytest tests/",
  "concept_tags": ["search", "arrays"],
  "diagnostic_cases": []
}
```

- `lesson_id` is `<language>_<track>.lesson_<nn_slug>` and must start with
  a letter or digit and contain only letters, numbers, `.`, `_`, `-`
  (it doubles as a path segment downstream, so `..` can never validate).
- `language` is one of `python`, `java`, `javascript`, `typescript`,
  `go`, `rust` (`SUPPORTED_LANGUAGES` in `src/ducky/pack.py`). `track`
  is free-form (`basics`, `dsa`, `architecture`, ...).
- `prerequisites` lists earlier `lesson_id`s in the same track.

## Adding a lesson

1. Copy the nearest lesson in the same language/track and rename to the
   next `<NN>_<slug>`.
2. Update `manifest.json` (`lesson_id`, `title`, `entry_file`,
   `prerequisites`, `concept_tags`).
3. Write `INSTRUCTIONS.md`, the starter stub, tests, and `_solution/`.
4. For Java: the entry class is the entry-file stem in the default
   package, methods are `static`, and teacher tests are `*Test.java`
   classes with `public static void test*` methods using the `assertEq`
   helper (see `src/ducky/java_driver.py`). No build tool or JUnit jar
   is involved; grading compiles with `javac` and runs a generated
   reflection harness.
5. For JavaScript/TypeScript/Go/Rust, follow the per-language
   conventions in `docs/LANGUAGES.md` (CommonJS exports, erasable
   TypeScript only, `package main` with no `main` func, composed
   single-file Rust with asserted `actual, expected` order).
5. Validate and grade the solution before committing:

   ```bash
   uv run --extra dev python -c "
   from ducky.validator import validate_duckypack
   print(validate_duckypack('<NN_slug>.duckypack'))"
   ```

   (`validate_duckypack` takes a built pack; build one with
   `ducky.pack.create_duckypack`, or run `run_pack` on a pack built from
   the lesson with `_solution/` staged as the student file.)

## Discovery

`ducky.workspace.scan_workspace_for_lessons` finds lessons recursively:
any directory holding a `manifest.json` qualifies (this is how nested
language/track lessons and Java lessons are discovered), with the legacy
flat `tests/*.py` detection kept for older workspaces.
