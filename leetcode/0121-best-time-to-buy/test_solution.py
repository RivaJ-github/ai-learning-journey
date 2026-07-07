from solution import Solution


def test_example_1():
    assert Solution().maxProfit([7, 1, 5, 3, 6, 4]) == 5


def test_example_2_no_profit():
    assert Solution().maxProfit([7, 6, 4, 3, 1]) == 0


def test_single_day():
    assert Solution().maxProfit([5]) == 0


def test_all_equal():
    assert Solution().maxProfit([3, 3, 3]) == 0


def test_monotonic_increasing():
    assert Solution().maxProfit([1, 2, 3, 4, 5]) == 4


def test_min_at_last_day():
    assert Solution().maxProfit([5, 4, 3, 2, 1]) == 0


def test_buy_low_late():
    assert Solution().maxProfit([3, 8, 1, 9]) == 8
