# using two pointers
# stagger the pointers initially,
# if selling price is less than buying price, make it buying, and shift
# keep moving selling, and updating max_profit
# untill a lower entry is found

class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        lp = 0
        rp = 1

        max_profit = 0

        while rp < len(prices):
            if prices[lp] > prices[rp]:
                lp = rp

            max_profit = max(max_profit, prices[rp] - prices[lp])

            rp += 1

        return max_profit
            