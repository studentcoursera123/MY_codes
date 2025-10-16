def secondLargest(nums):
    n = len(nums)
    if n < 2:
        return -1
    largest = second = float("-inf")
    
    for num in nums:
        if num > largest:
            second = largest
            largest = num
        elif num > second and num!=largest:
            second = num
    return second

nums = [1, 10, 23, 45, 33, 56]
print(secondLargest(nums))            