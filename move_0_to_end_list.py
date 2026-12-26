# move zero too the end of the list
nums = [1 ,0, 2, 5, 3, 9, 0,0,2, 8, 0]
# def move_end(nums):
#     n = len(nums)
#     for i in range(0, n):
#         if nums[i] == 0:
#             for j in range(i+1,n):
#                 if nums[j] != 0:
#                     nums[j], nums[i] = nums[i] , nums[j]
#                 i+=1
#             j+=1
#     return nums

# print(move_end(nums))
                
# def zero_end(nums):
#     n = len( nums)
#     temp = []
#     for i in range(0,n):
#         if nums[i] != 0:
#             temp.append(nums[i])
#     nz = len(temp)
#     for i in range(0,nz):
#         nums[i] = temp[i]
#     for i in range(nz, n):
#         nums[i] = 0
#     return nums
# print(zero_end(nums))


def zero_e(nums):
    if len(nums) == 1:
        return
    i = 0
    while i<len(nums):
        if nums[i] == 0:
            break
        i+=1
    if i == len(nums):
        return
    j= i+1

    while j < len(nums):
        if nums[j] != 0:
            nums[j], nums[i] = nums[i] , nums[j]
            i+=1
        j+=1

    return nums
print(zero_e(nums))
