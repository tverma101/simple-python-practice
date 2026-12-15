pub fn binary_search(arr: &[i32], target: i32) -> i32 {
    let mut lo: i32 = 0;
    let mut hi: i32 = arr.len() as i32 - 1;
    while lo <= hi {
        let mid = (lo + hi) / 2;
        let value = arr[mid as usize];
        if value == target {
            return mid;
        } else if value < target {
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    -1
}
