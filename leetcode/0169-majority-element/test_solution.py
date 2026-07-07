from solution import Solution


def test_example_1():
    assert Solution().majorityElement([3, 2, 2]) == 2


def test_example_2():
    assert Solution().majorityElement([2, 2, 1, 1, 1, 2, 2]) == 2


def test_single_element():
    assert Solution().majorityElement([7]) == 7


def test_all_same():
    assert Solution().majorityElement([5, 5, 5, 5]) == 5


def test_negative_numbers():
    assert Solution().majorityElement([-1, -1, 2]) == -1


def test_majority_at_end():
    assert Solution().majorityElement([1, 2, 3, 4, 4, 4, 4]) == 4
