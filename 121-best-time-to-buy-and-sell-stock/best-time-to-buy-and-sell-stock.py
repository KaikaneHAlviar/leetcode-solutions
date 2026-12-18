class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
        profit = 0
        minP = prices[0]

        for x in prices:

            if x - minP > profit:
                profit = x - minP 

            if x < minP:
                minP = x
            
        return profit