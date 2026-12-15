class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        m=0
        n=prices[0]
        for i in range(1,len(prices)):
            if prices[i]<n:
                n=prices[i]
            else:
                m=max(m,(prices[i]-n))

        return m


        

        
        