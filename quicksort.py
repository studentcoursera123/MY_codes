class Solution:
    def QuickSort(self, arr, low, high):
        if low < high:
            P_index = self.partition(arr, low, high)
            self.QuickSort(arr, low, P_index - 1)
            self.QuickSort(arr, P_index + 1, high)
        return arr

    def partition(self, arr, low, high):
        pivot = arr[low]
        i = low
        j = high

        while i < j:
            while i <= high - 1 and arr[i] <= pivot:
                i += 1
            while j >= low + 1 and arr[j] > pivot:
                j -= 1
            if i < j:
                arr[i], arr[j] = arr[j], arr[i]

        arr[low], arr[j] = arr[j], arr[low]
        return j


# Example usage
arr = [3, 1, 2, 4, 1, 5, 2, 6, 4]
obj = Solution()
print(obj.QuickSort(arr, 0, len(arr) - 1))
