"""
LeetCode 0121 - Best Time to Buy and Sell Stock

双指针
"""

from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = prices[0]
        profit = 0
        for price in prices[1:]:
            if (profit < price - min_price):
                profit = price - min_price
            elif price < min_price:
                min_price = price
        return profit
