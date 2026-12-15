function mergeSorted(a: number[], b: number[]): number[] {
  const result: number[] = [];
  let i: number = 0;
  let j: number = 0;
  while (i < a.length && j < b.length) {
    if (a[i] <= b[j]) {
      result.push(a[i]);
      i++;
    } else {
      result.push(b[j]);
      j++;
    }
  }
  while (i < a.length) {
    result.push(a[i]);
    i++;
  }
  while (j < b.length) {
    result.push(b[j]);
    j++;
  }
  return result;
}
module.exports = { mergeSorted };
