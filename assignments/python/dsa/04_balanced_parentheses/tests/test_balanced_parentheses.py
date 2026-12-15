from balanced_parentheses import is_balanced


def test_simple_pairs():
    assert is_balanced("()") is True
    assert is_balanced("[]") is True
    assert is_balanced("{}") is True
    assert is_balanced("()[]{}") is True


def test_nested_correctly():
    assert is_balanced("([{}])") is True
    assert is_balanced("{[()]}") is True


def test_wrong_order():
    assert is_balanced("([)]") is False
    assert is_balanced("}{") is False
    assert is_balanced("][][") is False


def test_unclosed_or_extra():
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("(()") is False
    assert is_balanced("())") is False


def test_ignores_other_characters():
    assert is_balanced("a(b[c]d)e") is True
    assert is_balanced("hello") is True
    assert is_balanced("x[y") is False


def test_empty_string():
    assert is_balanced("") is True
