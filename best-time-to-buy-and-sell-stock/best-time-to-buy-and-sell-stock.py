// LeetCode Solution: Best Time To Buy And Sell Stock
// Submitted: 2026-12-11T16:24:58.178Z
// Language: Python3

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_value = float('inf')
        max_value = 0

        for price in prices:
            if price < min_value:
                min_value = price
            profit = price - min_value
            if profit > max_value:
                max_value = profit
        return max_value
        