# nums = [55, 32, -97, 99, 3, 67]
# n=len(nums)
# lrg_num = nums[0]
# for i in range(0 , n):
#     if nums[i] > lrg_num:
#         lrg_num = nums[i]
#         i+=1

# print(lrg_num) 

def larget_number(nums):
    largest = float("-inf")
    for i in range (0, len(nums)):
        largest = max(largest , nums[i])
    return largest
print(larget_number([55, 32, -97, 99, 3, 67]))