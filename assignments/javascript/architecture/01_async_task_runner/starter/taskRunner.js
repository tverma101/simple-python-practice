async function runSequential(tasks) {
  // Await each task in order. Trap: starting all tasks at once breaks sequencing.
  return [];
}
async function runParallel(tasks) {
  // Start all tasks, return results in input order.
  return [];
}
module.exports = { runSequential, runParallel };
