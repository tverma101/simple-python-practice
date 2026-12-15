from linked_list_reverse import ListNode, reverse_list


def build(values):
    head = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head):
    values = []
    node = head
    while node is not None:
        values.append(node.val)
        node = node.next
        assert len(values) < 100, "list traversal looks like a cycle"
    return values


def test_empty_list():
    assert reverse_list(None) is None
    assert to_list(reverse_list(None)) == []


def test_single_node():
    assert to_list(reverse_list(build([1]))) == [1]


def test_two_nodes():
    assert to_list(reverse_list(build([1, 2]))) == [2, 1]


def test_longer_list():
    assert to_list(reverse_list(build([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]


def test_reversing_twice_restores():
    once = reverse_list(build([1, 2, 3]))
    twice = reverse_list(once)
    assert to_list(twice) == [1, 2, 3]
