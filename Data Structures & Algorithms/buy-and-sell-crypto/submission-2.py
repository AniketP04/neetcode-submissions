class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfits = 0
        minPrice = float('inf')

        for current in prices:
            maxProfits = max(maxProfits, current - minPrice)
            minPrice = min(minPrice, current)
        return maxProfits