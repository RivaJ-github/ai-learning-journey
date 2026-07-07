"""
LeetCode 0049 - Group Anagrams

哈希分组：字母计数编码作 key，O(n * k)
"""

from typing import List


class Solution:
    def getCode(self, str: str) -> str:
        counts = [0] * 26
        for char in str:
            counts[ord(char) - ord('a')] += 1
        code = ""
        for i, count in enumerate(counts):
            if count > 0:
                code += chr(i + ord('a')) * count
        return code

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for str in strs:
            code = self.getCode(str)
            if code not in dict:
                dict[code] = []
            dict[code].append(str)
        return list(dict.values())

if __name__ == "__main__":
    print(Solution().groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))