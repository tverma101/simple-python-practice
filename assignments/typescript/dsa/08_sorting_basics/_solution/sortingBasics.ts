function bubbleSort(arr: number[]): number[] {
  const result: number[] = arr.slice();
  const n: number = result.length;
  for (let i: number = 0; i < n; i++) {
    let swapped: boolean = false;
    for (let j: number = 0; j < n - 1 - i; j++) {
      if (result[j] > result[j + 1]) {
        const tmp: number = result[j];
        result[j] = result[j + 1];
        result[j + 1] = tmp;
        swapped = true;
      }
    }
    if (!swapped) {
      break;
    }
  }
  return result;
}
module.exports = { bubbleSort };
