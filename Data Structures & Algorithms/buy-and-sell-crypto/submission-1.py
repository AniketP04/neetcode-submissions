class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfits = 0
        miniBuyPrice = float('inf')

        for current_price in prices:
            maxProfits = max(maxProfits, current_price - miniBuyPrice)
            miniBuyPrice = min(miniBuyPrice, current_price)
        return maxProfits