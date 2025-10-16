class Solution:
    def merge_arr(self, left, right):
        result = []
        i = j = 0
        n = len(left)
        m = len(right)

        while i < n and j < m:
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        # Add remaining elements
        while i < n:
            result.append(left[i])
            i += 1
        while j < m:
            result.append(right[j])
            j += 1

        return result

    def mergeSort(self, arr):
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left_arr = arr[:mid]
        right_arr = arr[mid:]

        left = self.mergeSort(left_arr)
        right = self.mergeSort(right_arr)

        return self.merge_arr(left, right)


# Example usage
arr = [3, 1, 2, 4, 1, 5, 2, 6, 4]
obj = Solution()
print(obj.mergeSort(arr))
