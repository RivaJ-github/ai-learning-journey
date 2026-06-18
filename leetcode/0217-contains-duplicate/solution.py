"""
LeetCode 0217 - Contains Duplicate

哈希表 O(n)
"""

from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        dic = {}
        for x in nums:
            if x in dic:
                return True
            dic[x] = True
        return False
