"""
LeetCode 0015 - 3Sum

双指针 O(n^2)
"""

from typing import List


class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = list()
        i = 0
        while i < len(nums) - 2:
            if nums[i] > 0:
                break
            L = i + 1
            R = len(nums) - 1
            while L < R:
                if nums[i] + nums[L] + nums[R] == 0:
                    result.append([nums[i], nums[L], nums[R]])
                    L += 1
                    R -= 1
                    while L < R and nums[L] == nums[L - 1]:
                        L += 1
                    while L < R and nums[R] == nums[R + 1]:
                        R -= 1
                elif nums[i] + nums[L] + nums[R] < 0:
                    L += 1
                    while L < R and nums[L] == nums[L - 1]:
                        L += 1          
                else:
                    R -= 1
                    while L < R and nums[R] == nums[R + 1]:
                        R -= 1
            i += 1
            while i < len(nums) - 2 and nums[i - 1] == nums[i]:
                i += 1
        return result

if __name__ == "__main__":
    pass