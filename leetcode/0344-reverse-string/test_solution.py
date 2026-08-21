from solution import Solution


def test_example_1():
    s = ["h", "e", "l", "l", "o"]
    Solution().reverseString(s)
    assert s == ["o", "l", "l", "e", "h"]


def test_example_2():
    s = ["H", "a", "n", "n", "a", "h"]
    Solution().reverseString(s)
    assert s == ["h", "a", "n", "n", "a", "H"]


def test_empty_array():
    s = []
    Solution().reverseString(s)
    assert s == []


def test_single_element():
    s = ["a"]
    Solution().reverseString(s)
    assert s == ["a"]


def test_two_elements():
    s = ["a", "b"]
    Solution().reverseString(s)
    assert s == ["b", "a"]


def test_even_length():
    s = ["a", "b", "c", "d"]
    Solution().reverseString(s)
    assert s == ["d", "c", "b", "a"]


def test_odd_length():
    s = ["a", "b", "c", "d", "e"]
    Solution().reverseString(s)
    assert s == ["e", "d", "c", "b", "a"]


def test_all_same_chars():
    s = ["a", "a", "a", "a"]
    Solution().reverseString(s)
    assert s == ["a", "a", "a", "a"]