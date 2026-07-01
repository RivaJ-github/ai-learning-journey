from solution import Solution


def test_example_1():
    assert Solution().singleNumber([2, 2, 1]) == 1


def test_example_2():
    assert Solution().singleNumber([4, 1, 2, 1, 2]) == 4


def test_example_3_single_element():
    assert Solution().singleNumber([1]) == 1


def test_with_zero():
    assert Solution().singleNumber([0, 1, 0]) == 1


def test_negative_numbers():
    assert Solution().singleNumber([-1, -1, 5]) == 5


def test_larger_array():
    assert Solution().singleNumber([1, 3, 1, 2, 3, 4, 2]) == 4
