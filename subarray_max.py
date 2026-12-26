# find the maximum value of subarray
nums = [3,6,-2,8,-6,0,-2,8,3,12]
# brute force solution TC--> O(n^2)
# def sub_array(nums):
#     n = len(nums)
#     maxi = float("-inf")
#     for i in range(0,n):
#         total = 0
#         for j in range(0,n):
#             total = total + nums[j]
#             maxi = max(maxi , total)
#     return maxi


def sub_array(nums):
    n = len(nums)
    maxi = float("-inf")
    total = 0
    for i in range(0,n):
        total = total + nums[i]
        maxi = max(maxi , total)
        if total < 0:
            total = 0
    return maxi
print(sub_array(nums))