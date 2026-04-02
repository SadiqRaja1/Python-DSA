class Solution :
    def maxProfit(self, prices:set) -> int :
        profit = 0
        curr = prices[0]
        i = 1

        for i in range(len(prices)) :
            if prices[i] < curr :
                curr = prices[i]
            else :
                profit = max(profit, prices[i]-curr)
                
        return profit
    
if __name__ == "__main__":
    prices = [10,1,5,6,7,1]

    obj = Solution()
    print(obj.maxProfit(prices))