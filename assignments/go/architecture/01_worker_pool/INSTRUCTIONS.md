Implement `runWorkers(jobs []int, workerCount int) []int` in `worker_pool.go`: square each job with a worker pool and return the results in input order.

1. Make `results` with `make([]int, len(jobs))` and return it at once if `jobs` is empty.
2. Create a jobs channel and a results channel; carry each job's index through both.
3. Start exactly `workerCount` goroutines guarded by a `sync.WaitGroup`; each squares values from the jobs channel and sends `index` plus result onward.
4. Send every job into the jobs channel from a separate goroutine, then close it.
5. Close the results channel once the `WaitGroup` finishes (in its own goroutine); place each result by `results[index]`.
6. Run `ducky test`.

Example: `runWorkers([]int{1, 2, 3, 4}, 2)` returns `[]int{1, 4, 9, 16}`.

Trap: appending results as workers finish scrambles the order - place each result by its carried index instead.
