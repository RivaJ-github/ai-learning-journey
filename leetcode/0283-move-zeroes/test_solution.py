from solution import Solution


def test_example_1():
    nums = [0, 1, 0, 3, 12]
    Solution().moveZeroes(nums)
    assert nums == [1, 3, 12, 0, 0]


def test_example_2():
    nums = [0]
    Solution().moveZeroes(nums)
    assert nums == [0]


def test_no_zeros():
    nums = [1, 2, 3]
    Solution().moveZeroes(nums)
    assert nums == [1, 2, 3]


def test_all_zeros():
    nums = [0, 0, 0]
    Solution().moveZeroes(nums)
    assert nums == [0, 0, 0]


def test_zeros_at_end():
    nums = [1, 2, 3, 0, 0]
    Solution().moveZeroes(nums)
    assert nums == [1, 2, 3, 0, 0]


def test_zeros_at_front():
    nums = [0, 0, 1, 2]
    Solution().moveZeroes(nums)
    assert nums == [1, 2, 0, 0]


def test_with_duplicates():
    nums = [0, 0, 1, 1, 0, 2]
    Solution().moveZeroes(nums)
    assert nums == [1, 1, 2, 0, 0, 0]
