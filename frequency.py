def frequency(nums):
    freq = {}
    for num in nums:
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1
            
    for key, value in freq.items():
        print(f"{key}: {value}")

nums = [1, 2, 1, 3, 3, 2, 4, 5]
frequency(nums)
   
''' return freq.get(x, 0)  # returns 0 if x not found

nums = [1,2,1,3,3,2,4,5]
x = 1
print(frequency(nums, x))'''
            
            