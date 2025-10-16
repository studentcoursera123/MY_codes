def is_sorted(nums):
    n = len(nums)
    if n == 1:
        return True
    for i in range(0, n-1):
        if nums[i] > nums[i+1]:
            return False
    return True    
        
nums = [ 1, 12, 7, 9, 15, 23]
print(is_sorted(nums))