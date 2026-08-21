from solution import Solution


def test_example_1():
    nums = [1, 1, 2]
    k = Solution().removeDuplicates(nums)
    assert k == 2
    assert nums[:2] == [1, 2]


def test_example_2():
    nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    k = Solution().removeDuplicates(nums)
    assert k == 5
    assert nums[:5] == [0, 1, 2, 3, 4]


def test_all_same():
    nums = [2, 2, 2, 2, 2]
    k = Solution().removeDuplicates(nums)
    assert k == 1
    assert nums[:1] == [2]


def test_no_duplicates():
    nums = [1, 2, 3, 4, 5]
    k = Solution().removeDuplicates(nums)
    assert k == 5
    assert nums[:5] == [1, 2, 3, 4, 5]


def test_single_element():
    nums = [1]
    k = Solution().removeDuplicates(nums)
    assert k == 1
    assert nums[:1] == [1]


def test_negative_numbers():
    nums = [-1, -1, -1, 0, 1]
    k = Solution().removeDuplicates(nums)
    assert k == 3
    assert nums[:3] == [-1, 0, 1]


def test_large_sorted_input():
    nums = [1] * 1000 + [2] * 1000 + [3] * 1000 + [4] * 1000 + [5] * 1000 + [6] * 1000 + [7] * 1000 + [8] * 1000
    k = Solution().removeDuplicates(nums)
    assert k == 8
    assert nums[:8] == [1, 2, 3, 4, 5, 6, 7, 8]
