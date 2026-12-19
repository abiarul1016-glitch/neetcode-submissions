# using pointers approach

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        if len(prices) <= 1:
            return 0

        lp = 0
        rp = 1

        profit = prices[rp] - prices[lp]

        while rp != len(prices) - 1:
            if prices[rp] < prices[lp]:
                lp = rp
            rp += 1

            profit = max(profit, prices[rp] - prices[lp])

        if profit <= 0:
            return 0
        else:
            return profit