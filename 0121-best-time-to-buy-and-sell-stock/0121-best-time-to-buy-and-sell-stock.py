class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l = 0
        r = 1
        profit = 0
        while r < len(prices):
            if prices[l] > prices[r] :
                l = r
            profit = max(profit, (prices[r]- prices[l]))
            r = r+ 1
        return profit

        