#  rearrange the array by the sign such as positive negative pos neg like that
nums = [5 , 10, -2, -6, -8, 7]

# def rearrange(nums):
#     n = len(nums)
#     pos_val , neg_val = [] , []
#     for i in range(0,n):
#         if nums[i] > 0:
#             pos_val.append(nums[i])
#         else:
#             neg_val.append(nums[i])
#     return pos_val , neg_val
# def arrange():
#     n , m=len(pos) , len(neg)
    


# optimal solution
def rearrange(nums):
    n = len(nums)
    result = [0]*n
    pos_index , neg_index = 0,1
    for i in range(0, n):
        if nums[i] >= 0:
            result[pos_index] = nums[i]
            pos_index+=2
        else:
            result[neg_index] = nums[i]
            neg_index+=2
    return result

print(rearrange(nums))