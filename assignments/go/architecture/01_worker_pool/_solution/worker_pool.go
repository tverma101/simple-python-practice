package main

import "sync"

func runWorkers(jobs []int, workerCount int) []int {
	results := make([]int, len(jobs))
	if len(jobs) == 0 {
		return results
	}
	if workerCount < 1 {
		workerCount = 1
	}
	type job struct {
		index int
		value int
	}
	type result struct {
		index int
		value int
	}
	jobCh := make(chan job)
	resultCh := make(chan result)
	var wg sync.WaitGroup
	for w := 0; w < workerCount; w++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for j := range jobCh {
				resultCh <- result{index: j.index, value: j.value * j.value}
			}
		}()
	}
	go func() {
		for i, v := range jobs {
			jobCh <- job{index: i, value: v}
		}
		close(jobCh)
	}()
	go func() {
		wg.Wait()
		close(resultCh)
	}()
	for r := range resultCh {
		results[r.index] = r.value
	}
	return results
}
