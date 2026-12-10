class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = prices[0]
        maxProfit = 0
        for i in prices:
            if i <= lowest:
                lowest = i
            else:
                currentProfit = i - lowest
                if currentProfit > maxProfit:
                    maxProfit = currentProfit

        return maxProfit


            


            



            
            