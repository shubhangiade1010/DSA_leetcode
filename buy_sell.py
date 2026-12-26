#  we give a stock prices set and we want a maximum profit of the stock
# one condition you can't buy at the same day
nums = [7 , 2 ,5,  1 ,6, 9, 3, 7]
# brute force solution 
# def buy_sell(nums):
#     n = len(nums)
#     maxi_profit = 0
#     for i in range(0 , n-1):
#         for j in range(i+1, n):
#             if nums[i] < nums[j]:
#                 p = nums[j] - nums[i]
#                 maxi_profit = max(maxi_profit , p)
#     return maxi_profit

# optimal solution
def buy_sell(prices):
    n = len(prices)
    max_profit = float("-inf")
    min_price = prices[0]
    for i in range(0,n):
        min_price = min(min_price , prices[i])
        max_profit = max(max_profit , prices[i]-min_price)
    return max_profit

print(buy_sell(nums))