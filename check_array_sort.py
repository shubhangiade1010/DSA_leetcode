#  check array sorted or not in true / false
def array_sort(nums):
    n = len(nums)
    for i in range(0, n-1):
        if nums[i] > nums[i+1] :
            return False
    return True
nums = [2 , 3, 4, 5 ,7, 8 ,9]
print(array_sort(nums))