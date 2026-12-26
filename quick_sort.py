def  partition(nums, low, high):
    pivot = nums[low]
    i , j = low , high
    while  i < j:
        while nums[i] <= pivot and i <= high-1:
            i += 1
        while nums[j] > pivot and j >= low+1:
            j -= 1
        if i < j:
            nums[i], nums[j] = nums[j] , nums[i]
    nums[low] , nums[j] = nums[j] , nums[low]
    return j

def quick_sort(nums, low , high):
    if low < high:
        p_idx = partition(nums , low , high)
        quick_sort(nums , low , p_idx-1)
        quick_sort(nums , p_idx + 1 , high)

nums = [4, 1, 7, 6 ,3 ,2, 8]
n= len(nums)
nums1 = quick_sort(nums , 0 , n-1)
print("Sorting Array: ", nums1)