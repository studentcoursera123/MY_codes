def CountFreq(arr):
    n = len(arr)
    result = [0]*n
    for num in arr:
        if 1 <= num <= n:
            result[num-1] += 1
    return result

arr =[1,1,2,3,4,3,1,2,4]
print(CountFreq(arr))        