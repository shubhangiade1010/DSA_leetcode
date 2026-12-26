nums = [55 , 32, -97 , 99 , 3 , 67]
# second = sorted(nums)        #brute solution
# print(second)
# print(second[-2])

# def second_largest(nums):                     #better solution
#     n = len(nums)
#     largest = float("-inf")
#     second_larg = float("-inf")
#     for i in range(0, n):
#         largest = max(largest , nums[i])
#     for i in range(0, n):
#         if nums[i] > second_larg and nums[i] != largest:
#             second_larg = nums[i]
#     return second_larg

# print(second_largest(nums))

def second_largest(nums):                   #optimal solution
    n = len(nums)
    largest = float("-inf")
    sec_lrge = float("-inf")
    for i in range(0 , n):
        if nums[i] > largest :
            sec_lrge = largest
            largest = nums[i]
        elif nums[i] > sec_lrge and sec_lrge != largest:
            sec_lrge = nums[i]
    return sec_lrge

print(second_largest(nums))