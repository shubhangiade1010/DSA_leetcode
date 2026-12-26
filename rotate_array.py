# rotate array by one place
nums = [2 , 3, 5, 7, 8, 3, 9, 2 ,1 ,6,]
def rotate_arr(nums):
    n = len(nums)
    temp = nums[-1]
    for i in range(n-2, -1, -1):
        nums[i+1] = nums[i]
    nums[i] + temp
    return nums
print(rotate_arr(nums))