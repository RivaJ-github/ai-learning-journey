"""
LeetCode 0136 - Single Number

异或：O(n) 时间，O(1) 空间
"""

from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        res = 0
        for num in nums:
            res ^= num
        return res
