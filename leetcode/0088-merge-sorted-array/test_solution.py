from solution import Solution

def test_example_1():
    A = [1,2,3,0,0,0]
    m = 3
    B = [2,5,6]
    n = 3
    Solution().merge(A, m, B, n)
    assert A == [1,2,2,3,5,6]

def test_example_2():
    A = [1]
    m = 1
    B = []
    n = 0
    Solution().merge(A, m, B, n)
    assert A == [1]

def test_example_3():
    A = [0]
    m = 0
    B = [1]
    n = 1
    Solution().merge(A, m, B, n)
    assert A == [1]