from solution import Solution as BruteForceSolution
from solution_optimized import Solution as HashSolution


def _assert_valid_pair(nums, target, ans):
    assert len(ans) == 2
    i, j = ans
    assert i != j
    assert 0 <= i < len(nums)
    assert 0 <= j < len(nums)
    assert nums[i] + nums[j] == target


def test_example_1():
    nums = [2, 7, 11, 15]
    target = 9

    brute_ans = BruteForceSolution().twoSum(nums, target)
    hash_ans = HashSolution().twoSum(nums, target)

    assert brute_ans == [0, 1]
    assert hash_ans == [0, 1]


def test_example_2_with_duplicates():
    nums = [3, 2, 4]
    target = 6

    brute_ans = BruteForceSolution().twoSum(nums, target)
    hash_ans = HashSolution().twoSum(nums, target)

    _assert_valid_pair(nums, target, brute_ans)
    _assert_valid_pair(nums, target, hash_ans)


def test_example_3_same_value_twice():
    nums = [3, 3]
    target = 6

    brute_ans = BruteForceSolution().twoSum(nums, target)
    hash_ans = HashSolution().twoSum(nums, target)

    _assert_valid_pair(nums, target, brute_ans)
    _assert_valid_pair(nums, target, hash_ans)


def test_negative_numbers():
    nums = [-1, -2, -3, -4, -5]
    target = -8

    brute_ans = BruteForceSolution().twoSum(nums, target)
    hash_ans = HashSolution().twoSum(nums, target)

    _assert_valid_pair(nums, target, brute_ans)
    _assert_valid_pair(nums, target, hash_ans)
