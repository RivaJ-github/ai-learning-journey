"""
LeetCode 0128 - Longest Consecutive Sequence

哈希表 O(n)
"""

from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        num_set = set(nums)
        for num in num_set:
            if num - 1 not in num_set:
                current = num
                current_longest = 1
                while current + 1 in num_set:
                    current += 1
                    current_longest += 1
                longest = max(longest, current_longest)
        return longest

if __name__ == "__main__":
    pass