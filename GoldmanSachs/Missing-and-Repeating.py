
class Solution:

    def findTwoElement(self, arr):
        n = len(arr)
        expected_sum = n * (n + 1) // 2
        expected_sq = n * (n + 1) * (2 * n + 1) // 6

        actual_sum = 0
        actual_sq = 0

        for x in arr:
            actual_sum += x
            actual_sq += x * x

        diff = actual_sum - expected_sum
        sq_diff = actual_sq - expected_sq
        total_sum = sq_diff // diff

        rep = (diff + total_sum) // 2
        mis = rep - diff

        return [rep, mis]


# Test cases
s = Solution()

arr1 = [1, 3, 3]
print("Test Case 1:", s.findTwoElement(arr1))

arr2 = [4, 3, 6, 2, 1, 1]
print("Test Case 2:", s.findTwoElement(arr2))

arr3 = [2, 2]
print("Test Case 3:", s.findTwoElement(arr3))

arr4 = [1, 1]
print("Test Case 4:", s.findTwoElement(arr4))

arr5 = [5, 3, 1, 2, 2]
print("Test Case 5:", s.findTwoElement(arr5))

