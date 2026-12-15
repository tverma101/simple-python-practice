fn assert_eq_val<T: std::fmt::Debug + PartialEq>(expected: T, actual: T) {
    assert_eq!(actual, expected);
}

fn list_from(values: &[i32]) -> Option<Box<ListNode>> {
    let mut head: Option<Box<ListNode>> = None;
    for &value in values.iter().rev() {
        head = Some(Box::new(ListNode {
            value,
            next: head,
        }));
    }
    head
}

fn flatten(mut head: Option<Box<ListNode>>) -> Vec<i32> {
    let mut out: Vec<i32> = Vec::new();
    while let Some(node) = head {
        out.push(node.value);
        head = node.next;
    }
    out
}

#[test]
fn test_empty_list() {
    let actual_vec = flatten(reverse_list(None));
    let expected_vec: Vec<i32> = vec![];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_single_node() {
    let actual_vec = flatten(reverse_list(list_from(&[1])));
    let expected_vec = vec![1];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_two_nodes() {
    let actual_vec = flatten(reverse_list(list_from(&[1, 2])));
    let expected_vec = vec![2, 1];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_longer_list() {
    let actual_vec = flatten(reverse_list(list_from(&[1, 2, 3, 4, 5])));
    let expected_vec = vec![5, 4, 3, 2, 1];
    assert_eq!(actual_vec, expected_vec);
}

#[test]
fn test_reversing_twice_restores() {
    let once = reverse_list(list_from(&[1, 2, 3]));
    let actual_vec = flatten(reverse_list(once));
    let expected_vec = vec![1, 2, 3];
    assert_eq!(actual_vec, expected_vec);
}
