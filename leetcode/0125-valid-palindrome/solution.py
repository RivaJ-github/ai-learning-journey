"""
LeetCode 0125 - Valid Palindrome

双指针
"""

from typing import List


class Solution:
    def isPalindrome(self, s: str) -> bool:
        filtered = ''.join(ch for ch in s if ch.isalnum()).lower()
        i, j = 0, len(filtered) - 1
        while i < j:
            if filtered[i] != filtered[j]:
                return False
            i += 1
            j -= 1
        return True
        
