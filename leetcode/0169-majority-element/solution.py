"""
LeetCode 0169 - Majority Element

Boyer-Moore 投票算法：O(n) 时间，O(1) 空间
"""

from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate: int
        count = 0
        for num in nums:
            if count == 0:
                candidate = num
            if num == candidate:
                count += 1
            else:
                count -= 1
        return candidate
