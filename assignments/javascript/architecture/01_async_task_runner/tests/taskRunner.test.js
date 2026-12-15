const { runSequential, runParallel } = require('../taskRunner.js');

function delayed(value, ms, events) {
  return () => new Promise((resolve) => {
    if (events) events.push("start" + value);
    setTimeout(() => {
      if (events) events.push("finish" + value);
      resolve(value);
    }, ms);
  });
}

test('runSequential starts tasks one at a time in order', async () => {
  const events = [];
  const tasks = [delayed(1, 30, events), delayed(2, 10, events), delayed(3, 20, events)];
  const results = await runSequential(tasks);
  assertEq([1, 2, 3], results);
  assertEq(["start1", "finish1", "start2", "finish2", "start3", "finish3"], events);
});
test('runParallel returns input order despite finishing order', async () => {
  const events = [];
  const tasks = [delayed(1, 30, events), delayed(2, 10, events), delayed(3, 20, events)];
  const results = await runParallel(tasks);
  assertEq([1, 2, 3], results);
  assertEq(["start1", "start2", "start3", "finish2", "finish3", "finish1"], events);
});
test('runSequential returns results in input order', async () => {
  const tasks = [delayed(1, 30), delayed(2, 10), delayed(3, 20)];
  assertEq([1, 2, 3], await runSequential(tasks));
});
test('empty task lists return empty arrays', async () => {
  assertEq([], await runSequential([]));
  assertEq([], await runParallel([]));
});
test('single task', async () => {
  assertEq([7], await runSequential([delayed(7, 10)]));
  assertEq([7], await runParallel([delayed(7, 10)]));
});
