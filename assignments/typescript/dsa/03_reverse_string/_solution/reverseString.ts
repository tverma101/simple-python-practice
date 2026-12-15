function reverseString(s: string): string {
  const chars: string[] = s.split("");
  let left: number = 0;
  let right: number = chars.length - 1;
  while (left < right) {
    const tmp: string = chars[left];
    chars[left] = chars[right];
    chars[right] = tmp;
    left++;
    right--;
  }
  return chars.join("");
}
module.exports = { reverseString };
