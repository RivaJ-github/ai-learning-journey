from solution import Solution


def test_leetcode_example_1():
    assert Solution().twoSum([2, 7, 11, 15], 9) == [1, 2]


def test_leetcode_example_2():
    assert Solution().twoSum([2, 3, 4], 6) == [1, 3]


def test_leetcode_example_3():
    assert Solution().twoSum([-1, 0], -1) == [1, 2]


def test_min_array_length():
    assert Solution().twoSum([1, 2], 3) == [1, 2]


def test_with_negative_numbers():
    # -3 + 8 = 5, indices 1 and 4 (1-indexed)
    assert Solution().twoSum([-3, 2, 5, 8], 5) == [1, 4]


def test_target_negative():
    assert Solution().twoSum([-5, -3, 0, 2], -8) == [1, 2]


def test_duplicates():
    # 1 + 5 = 6, indices 1 and 4 (1-indexed)
    assert Solution().twoSum([1, 3, 3, 5], 6) == [1, 4]


def test_larger_array():
    # 4 + 6 = 10, indices 4 and 6 (1-indexed)
    assert Solution().twoSum([1, 2, 3, 4, 5, 6], 10) == [4, 6]


def test_adjacent_elements():
    assert Solution().twoSum([1, 4, 5], 9) == [2, 3]


def test_both_end_elements():
    assert Solution().twoSum([1, 3, 7, 9], 10) == [1, 4]