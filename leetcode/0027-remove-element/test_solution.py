from solution import Solution


def test_example_1():
    nums = [3, 2, 2, 3]
    k = Solution().removeElement(nums, 3)
    assert k == 2
    assert nums[:2] == [2, 2]


def test_example_2():
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    k = Solution().removeElement(nums, 2)
    assert k == 5
    # 检查前5个元素都不等于2
    assert all(x != 2 for x in nums[:5])
    # 检查前5个元素包含正确的值（顺序可能不同）
    assert sorted(nums[:5]) == [0, 0, 1, 3, 4]


def test_all_same():
    nums = [3, 3, 3, 3, 3]
    k = Solution().removeElement(nums, 3)
    assert k == 0
    assert nums[:0] == []


def test_no_match():
    nums = [1, 2, 3, 4, 5]
    k = Solution().removeElement(nums, 6)
    assert k == 5
    assert nums[:5] == [1, 2, 3, 4, 5]


def test_single_element_match():
    nums = [3]
    k = Solution().removeElement(nums, 3)
    assert k == 0
    assert nums[:0] == []


def test_single_element_no_match():
    nums = [1]
    k = Solution().removeElement(nums, 3)
    assert k == 1
    assert nums[:1] == [1]


def test_empty_array():
    nums = []
    k = Solution().removeElement(nums, 3)
    assert k == 0
    assert nums[:0] == []


def test_negative_numbers():
    nums = [-1, -1, 0, 1, -1]
    k = Solution().removeElement(nums, -1)
    assert k == 2
    assert all(x != -1 for x in nums[:2])
    assert sorted(nums[:2]) == [0, 1]


def test_large_input():
    nums = [1] * 1000 + [2] * 1000 + [3] * 1000
    k = Solution().removeElement(nums, 2)
    assert k == 2000
    assert all(x != 2 for x in nums[:2000])
    assert nums[:2000].count(1) == 1000
    assert nums[:2000].count(3) == 1000