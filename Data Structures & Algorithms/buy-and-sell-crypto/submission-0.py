class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit = 0
        profit = 0
        for i in range(len(prices)-1):
            temp = prices[i+1] - prices[i]
            profit+=temp
            if (profit<0):
                profit = 0
            maxProfit = max(profit, maxProfit)
        return maxProfit