nums = [3, 4, 6, 2, 8, 5 ,9, 7, 1]
# by using pop function
def reverse_arr(nums , k):
    n = len(nums)
    rotation = k%n
    for i in range(0, k):
        lst = nums.pop()
        rvs = nums.insert(0,lst) 
# by using slicing

# by using loop