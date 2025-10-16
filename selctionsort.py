def selectionSort(arr):
    n = len(arr)
    i = 0

    for i in range (i, n):
        min_value = i
        for j in range(i+1, n):
            if arr[j] < arr[min_value]:
                min_value = j
        arr[i], arr[min_value] = arr[min_value], arr[i]
    return arr 

arr = [5,4,3,2,42]
print(selectionSort(arr))