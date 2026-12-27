class Solution(object):
    def incremovableSubarrayCount(self, nums):
        n = len(nums)
        left = 0

        while left + 1 < n and nums[left] < nums[left + 1]:
            left += 1

        if left == n - 1:
            return n * (n + 1) // 2

        right = n - 1

        while right - 1 >= 0 and nums[right - 1] < nums[right]:
            right -= 1

        ans = n - right + 1
        j = right

        for i in range(left + 1):
            while j < n and nums[j] <= nums[i]:
                j += 1
            ans += n - j + 1

        return ans


sol = Solution()

print(sol.incremovableSubarrayCount([1, 2, 3, 4]))
print(sol.incremovableSubarrayCount([6, 5, 7, 8]))
print(sol.incremovableSubarrayCount([8, 7, 6, 6]))
print(sol.incremovableSubarrayCount([1, 1, 1]))
print(sol.incremovableSubarrayCount([1, 2, 3]))
print(sol.incremovableSubarrayCount([3, 2, 1]))
print(sol.incremovableSubarrayCount([1, 2, 2, 3]))
print(sol.incremovableSubarrayCount([5]))
print(sol.incremovableSubarrayCount([2, 1]))
print(sol.incremovableSubarrayCount([1, 3, 2, 4, 5]))