pub fn bubble_sort(arr: &[i32]) -> Vec<i32> {
    let mut result = arr.to_vec();
    let n = result.len();
    if n < 2 {
        return result;
    }
    for i in 0..n {
        let mut swapped = false;
        for j in 0..(n - 1 - i) {
            if result[j] > result[j + 1] {
                let tmp = result[j];
                result[j] = result[j + 1];
                result[j + 1] = tmp;
                swapped = true;
            }
        }
        if !swapped {
            break;
        }
    }
    result
}
