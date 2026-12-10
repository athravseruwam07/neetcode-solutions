class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = prices[0]
        maxProfit = 0
        for i in prices:
            if i <= lowest:
                lowest = i
            elif i - lowest > maxProfit:
                    maxProfit = i - lowest

        return maxProfit


            


            



            
            