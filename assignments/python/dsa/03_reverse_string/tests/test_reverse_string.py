from reverse_string import reverse_string


def test_basic_word():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"


def test_empty_and_single():
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"


def test_palindrome():
    assert reverse_string("racecar") == "racecar"


def test_spaces_and_punctuation():
    assert reverse_string("hi there!") == "!ereht ih"
    assert reverse_string("ab cd") == "dc ba"


def test_digits():
    assert reverse_string("12345") == "54321"
