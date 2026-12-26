# find the length of large consequtive number in the nums 
nums = [1 , 99, 101, 98, 2,5,3,100,1,1]

# # better solution 
# def lonest_consecutive(nums):
#     n =len(nums)
#     count = 0
#     max_len = float("-inf")
#     for i in range(0,n):
#         num = nums[i]
#         count = 1
#         while num+1 in nums:
#             count+=1
#             num+=1
#         max_len = max(max_len , count)
#     return max_len

# # brute force solution
# def lonest_consecutive(nums):
#     nums.sort()
#     count = 0
#     longest = 0
#     last_num = float("-inf")
#     for i in range(0,len(nums)):
#         num = nums[i]
#         if num-1 == last_num:
#             count +=1
#             last_num = num
#         elif num != last_num:
#             count = 1
#             last_num = num
#         longest = max(longest , count)
#     return longest

# optimal solution
def lonest_consecutive(nums):
    n = len(nums)
    my_set = set()
    longest = float("-inf")
    for i in range(0,n):
        my_set.add(nums[i])
    for num in my_set:
        if num-1 not in my_set:
            x = num
            count = 1
            while x+1 in my_set:
                count+=1
                x+=1
        longest = max(longest , count)
    return longest


print(lonest_consecutive(nums))