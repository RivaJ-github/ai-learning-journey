from solution import Solution


def test_example_1():
    assert Solution().longestConsecutive([100, 4, 200, 1, 3, 2]) == 4


def test_example_2():
    assert Solution().longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9


def test_empty_array():
    assert Solution().longestConsecutive([]) == 0


def test_single_element():
    assert Solution().longestConsecutive([7]) == 1


def test_with_duplicates():
    assert Solution().longestConsecutive([1, 2, 0, 1]) == 3


def test_negative_numbers():
    assert Solution().longestConsecutive([-1, 0, 1]) == 3


def test_no_consecutive():
    assert Solution().longestConsecutive([10, 30, 50]) == 1


def test_all_same_value():
    assert Solution().longestConsecutive([5, 5, 5]) == 1


def test_two_disjoint_sequences():
    assert Solution().longestConsecutive([1, 2, 3, 100, 101]) == 3
