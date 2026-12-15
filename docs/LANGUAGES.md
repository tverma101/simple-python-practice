# Languages

Ducky grades six languages: Python, Java, JavaScript, TypeScript, Go, and
Rust. Every language uses the same lesson pack shape (`manifest.json`,
`starter/`, `tests/`, `_solution/`) and the same report shape, so hints,
progress, and submissions behave identically. What differs is the driver
that compiles and runs the tests and the naming conventions lessons follow.

| Language | Driver | Run model | Entry convention |
|---|---|---|---|
| Python | pytest (in-process) | `pytest` against `tests/` | `solution.py`, plain functions |
| Java | `java_driver.py` | `javac` + reflective harness, JUnit XML | `public class`, `public static` methods |
| JavaScript | `js_driver.py` | Node + grading harness, JUnit XML | CommonJS `module.exports` |
| TypeScript | `js_driver.py` | Node type stripping + same harness | CommonJS exports, erasable types only |
| Go | `go_driver.py` | scratch module, `go test -json` | `package main`, no `main` func |
| Rust | `rust_driver.py` | composed file, `rustc --test` | `pub fn`, no `main`, no `#[test]` in entry |

Toolchains are discovered at runtime (`find_jdk`, `find_node`, `find_go`,
`find_rustc`, plus `DUCKY_*` env overrides). A lesson in a language whose
toolchain is missing fails grading with a setup report naming the missing
tool; it never silently passes.

## Shared grading guarantees

All drivers run student code under the same sandbox policy as Python:
scrubbed environment, resource limits via the rlimit bootstrap, capped
output, a tamper snapshot of the tests directory, and the
no-report-no-pass gate (a run that produces no test report can never
pass). Wrong answers report expected/actual values and a diagnosis
(`incorrect_logic`, `function_not_found`, `syntax_error`, ...) from the
shared classifier, whatever the language.

## JavaScript and TypeScript

Lessons are CommonJS. The entry exports with `module.exports = { fn }`
and teacher tests `require('../entry.js')`. The harness provides
`test(name, fn)` (async supported), `assertEq(expected, actual)` with
deep equality, `assertTrue`, `assertFalse`, and `assertNull`.

TypeScript lessons follow the same shape with type annotations. Node's
type stripping only erases syntax, so lessons use erasable TypeScript
only: annotations, interfaces, type aliases, and generics in type
positions. Enums, namespaces, parameter properties, and other
runtime-affecting syntax never appear in a lesson, and type errors are
not graded (a wrong annotation with right logic still passes).

## Go

The entry is one `package main` file with no `main` function. Grading
copies it into a scratch module (`module duckygrades`, `GOPROXY=off`)
with the teacher's `*_test.go` files and translates `go test -json`
events into the shared JUnit shape. Test helpers in lessons use the
message shape `expected:<X> but was:<Y>` so expected/actual extraction
is identical across languages.

## Rust

The entry is a single file with free `pub fn`s, no `main`, and no test
functions. Grading composes entry + teacher test files (each wrapped in
its own `#[cfg(test)]` module) into one file and compiles with
`rustc --test`. `assert_eq!` failures are parsed from libtest's
`left:`/`right:` payload, so lesson tests write assertions as
`assert_eq!(actual, expected)` (usually via an `assert_eq_val(expected,
actual)` helper) to keep expected/actual in the right slots.

## Architecture showcases and mixing languages

Each non-Python language has one architecture-track lesson that shows
the language's defining structure, with signatures and test values
stated exactly in its instructions:

- JavaScript: `javascript_architecture.lesson_01_async_task_runner` —
  sequential vs parallel async task execution with `Promise.all`.
- TypeScript: `typescript_architecture.lesson_01_typed_event_emitter` —
  a generic typed event emitter (erasable generics only).
- Go: `go_architecture.lesson_01_worker_pool` — a channel-based worker
  pool with indexed results.
- Rust: `rust_architecture.lesson_01_result_pipeline` — iterator
  pipelines ending in `collect::<Result<...>>()`.

A .duckypack is single-language: the manifest `language` picks one
driver, and every source file in the pack follows that language's
conventions. "Mixing" happens at the curriculum level, not inside a
pack: the same DSA topic (binary search, BFS, ...) exists in every
language with the same semantics and test values, so a class can run
the Python track and the Go track side by side, or a student can redo
one lesson in another language to feel the differences. Cross-language
prerequisites are just `prerequisites` entries in the manifest.

## Adding a lesson in a new language

1. Copy the layout from an existing lesson in that language under
   `assignments/<language>/<track>/<NN>_<slug>/`.
2. Keep the entry/starter/tests/_solution file names in sync with
   `manifest.json` `entry_file`.
3. Write teacher tests that call only the public signature stated in
   `INSTRUCTIONS.md`, with at least three cases including edges.
4. Verify: build the pack with `create_duckypack`, validate it, grade
   `_solution/` (must pass) and the starter (must not pass) through
   `run_pack`.
