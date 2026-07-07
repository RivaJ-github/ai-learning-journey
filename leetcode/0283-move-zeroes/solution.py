"""
LeetCode 0283 - Move Zeroes

双指针：O(n) 时间，O(1) 空间
"""

from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        p = 0 # 记录已完成整理的非0数组的尾部
        for num in nums:
            if num != 0:
                nums[p] = num
                p += 1
        nums[p:] = [0] * (len(nums) - p) # p及后续位置置零
        
