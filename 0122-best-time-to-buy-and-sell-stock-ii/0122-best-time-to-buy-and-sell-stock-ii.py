class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        s=0
        for i in range(1,len(prices)):
            if prices[i-1]<prices[i]:
                g=prices[i]-prices[i-1]
                s+=g

        return s

        