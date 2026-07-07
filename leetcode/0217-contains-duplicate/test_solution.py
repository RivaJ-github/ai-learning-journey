from solution import Solution

def test_example_1():
    nums = [1,2,3,1]
    assert Solution().containsDuplicate(nums) == True

def test_example_2():
    nums = [1,2,3,4]
    assert Solution().containsDuplicate(nums) == False

def test_example_3():
    nums = []
    assert Solution().containsDuplicate(nums) == False

def test_example_4():
    nums = [0]
    assert Solution().containsDuplicate(nums) == False