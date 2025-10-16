def largestElement(arr):
    
    largest = arr[0]
    n = len(arr)
    if n ==1:
        return arr[0]
    
    for i in range(0, n):
        if arr[i] > largest:
            largest = arr[i]
    return largest

arr = [23,45,56,44,-12,96]
print(largestElement(arr))        
