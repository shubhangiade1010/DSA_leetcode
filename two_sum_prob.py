# # two number problem 
# # only one solution exists
# # once use element only
nums = [2,6,3,8,1,4,9,3,10,5,12]
# def two_prob(nums,target):        #brustforce solution
#     n = len(nums)
#     for i in range(0,n-1):
#         for j in range(i+1,n):
#             if nums[i] + nums[j] == target:
#                 return [i,j]

# print(two_prob(nums , 13))
def two_val(nums , target):
    n = len(nums)
    hash_map = {}
    for i in range(0,n):
        remaining = target - nums[i]
        if remaining in hash_map:
            return [hash_map[remaining] , i]
        hash_map[nums[i]] = i

print(two_val(nums , 13))