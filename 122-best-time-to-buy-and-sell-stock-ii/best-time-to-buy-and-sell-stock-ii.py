class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        # minP = prices[0]

        for x in range(len(prices) - 1):
            # profit = max(x - minP, profit)
            # minP = min(minP, x)
            if prices[x] < prices[x + 1]:
                profit += prices[x + 1] - prices[x]           
                print(profit)
        
        return profit