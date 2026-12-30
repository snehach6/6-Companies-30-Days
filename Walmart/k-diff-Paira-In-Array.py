class Solution(object):
    def findPairs(self, nums, k):
        nums.sort()
        n = len(nums)
        left = 0
        right = 1
        count = 0

        while left < n and right < n:
            if left == right:
                right += 1
                continue

            diff = nums[right] - nums[left]

            if diff == k:
                count += 1
                left += 1
                while left < n and nums[left] == nums[left - 1]:
                    left += 1
            elif diff < k:
                right += 1
            else:
                left += 1

        return count


sol = Solution()

print(sol.findPairs([3, 1, 4, 1, 5], 2))
print(sol.findPairs([1, 2, 3, 4, 5], 1))
print(sol.findPairs([1, 3, 1, 5, 4], 0))
print(sol.findPairs([1, 1, 1, 1, 1], 0))
print(sol.findPairs([1, 5, 3, 4, 2], 3))
print(sol.findPairs([-1, -2, -3, -4, -5], 2))
print(sol.findPairs([1, 2, 3], 5))
print(sol.findPairs([1], 0))
print(sol.findPairs([1, 1, 2, 2, 3, 3], 1))
print(sol.findPairs([0, 0, 0, 0], 0))