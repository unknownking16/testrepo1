nums = [2,4,1,3,5,8,6,7]
def bubble_sort(nums):
    n = len(nums)
    for i in range(0,n):
        for j in  range(0,n-i-1):
            if nums[j] > nums[j+1]:
                nums[j],nums[j+1] = nums[j+1],nums[j]
    return  nums

result  = bubble_sort(nums)
print(result)