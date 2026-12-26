nums = [2,3,6,1,7,3,9,2,0,4,2,5,3,8,2]
def linear_search(nums,target):
    for i in range(0 , len(nums)):
        if nums[i] == target:
            return i
    return -1

print(linear_search(nums , 4))