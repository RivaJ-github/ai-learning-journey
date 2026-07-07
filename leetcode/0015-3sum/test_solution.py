from solution import Solution


def normalize(triplets: list[list[int]]) -> list[list[int]]:
    return sorted([sorted(t) for t in triplets])


def test_example_1():
    assert normalize(Solution().threeSum([-1, 0, 1, 2, -1, -4])) == [
        [-1, -1, 2],
        [-1, 0, 1],
    ]


def test_example_2():
    assert Solution().threeSum([0, 1, 1]) == []


def test_example_3_all_zeros():
    assert normalize(Solution().threeSum([0, 0, 0])) == [[0, 0, 0]]


def test_no_solution():
    assert Solution().threeSum([1, 2, 3]) == []


def test_less_than_three_elements():
    assert Solution().threeSum([1, 2]) == []


def test_empty_array():
    assert Solution().threeSum([]) == []


def test_duplicate_values():
    assert normalize(Solution().threeSum([-2, 0, 0, 2, 2])) == [[-2, 0, 2]]


def test_multiple_triplets_with_duplicates():
    assert normalize(Solution().threeSum([-1, 0, 1, 0])) == [[-1, 0, 1]]


def test_all_negative_with_one_positive():
    assert normalize(Solution().threeSum([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6])) == [
        [-4, -2, 6],
        [-4, 0, 4],
        [-4, 1, 3],
        [-4, 2, 2],
        [-2, -2, 4],
        [-2, 0, 2],
    ]
