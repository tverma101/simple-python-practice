In `taskRunner.js`, implement `runSequential(tasks)` and `runParallel(tasks)` where each task is a zero-argument async function returning a number, and both functions return a promise for the results in input order.

1. In `runSequential`, loop over the tasks and `await` each task before starting the next one, pushing each result in order.
2. Start each sequential task only after the previous task has finished.
3. In `runParallel`, start every task first, for example with `Promise.all(tasks.map((t) => t()))`.
4. Return the collected results from both functions.
5. Run `ducky test`.

Example: with tasks delayed by 30ms, 10ms, and 20ms returning `1`, `2`, and `3`, both functions return `[1, 2, 3]`, but sequential starts them in order `1, 2, 3` while parallel starts all three at once.

Trap: finishing order is not input order - the 10ms task finishes first, so collecting results as tasks finish scrambles the output; keep results in input order.
