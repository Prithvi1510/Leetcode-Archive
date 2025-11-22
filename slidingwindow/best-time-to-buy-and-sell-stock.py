from typing import List

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        profit = -1
        for i in range(1, len(prices)):
            profit = max(prices[i] - buy, profit)
            buy = min(prices[i], buy)

        if profit < 0:
            return 0
        else:
            return profit


    

