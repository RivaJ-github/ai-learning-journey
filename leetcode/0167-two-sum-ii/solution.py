"""
LeetCode 0167 - Two Sum II - Input Array Is Sorted

双指针：O(n) 时间，O(1) 空间
"""

from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers) - 1
        while i < j:
            tmp = numbers[i] + numbers[j]
            if tmp == target:
                return [i+1, j+1]
            elif tmp > target:
                j -= 1
            else:
                i += 1
        return 
