import pytest

from laba_4.tasks import (
    divide_elements,
    flatten_list,
    group_by_length,
    is_pangram,
    is_strong_password,
    word_frequency,
)


@pytest.fixture
def sample_texts():
    return {
        "mixed": "Cat, cat! Dog. CAT?",
        "punct": '"Hello," — hello; (hello).',
        "empty": "   ",
    }


def test_is_pangram():
    assert is_pangram("The quick brown fox jumps over the lazy dog!") is True
    assert is_pangram("Pack my box with five dozen liquor jugs.") is True
    assert is_pangram("The quick brown fox jumps over the lazy d.") is False
    assert is_pangram("") is False
    assert is_pangram("!@#$%^&*()") is False


def test_group_by_length():
    assert group_by_length(["cat", "a", "dog", "pear", "sun"]) == {
        3: ["cat", "dog", "sun"],
        1: ["a"],
        4: ["pear"],
    }
    assert group_by_length(["go", "py", "js"]) == {2: ["go", "py", "js"]}
    assert group_by_length([]) == {}
    assert group_by_length(["", "hi", ""]) == {0: ["", ""], 2: ["hi"]}


def test_is_strong_password():
    assert is_strong_password("Str0ng!Pass") is True
    assert is_strong_password("S0!a") is False
    assert is_strong_password("StrongPass!") is False
    assert is_strong_password("str0ng!pass") is False
    assert is_strong_password("STR0NG!PASS") is False
    assert is_strong_password("StrongPass1") is False


def test_flatten_list():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]
    assert flatten_list([1, [2, [3, 4], 5], 6]) == [1, 2, 3, 4, 5, 6]
    assert flatten_list([[], [1, []], [[]]]) == [1]
    assert flatten_list([]) == []


def test_word_frequency(sample_texts):
    assert word_frequency(sample_texts["mixed"]) == {"cat": 3, "dog": 1}
    assert word_frequency(sample_texts["punct"]) == {"hello": 3}
    assert word_frequency(sample_texts["empty"]) == {}


def test_divide_elements():
    assert divide_elements([10, 20, 30], 2) == [5.0, 10.0, 15.0]
    assert divide_elements([-6, 12], -3) == [2.0, -4.0]
    assert divide_elements([1.5, 2.5], 0.5) == [3.0, 5.0]
    with pytest.raises(ValueError):
        divide_elements([1, 2, 3], 0)