class Solution(object):
    def largestDivisibleSubset(self, nums):
        nums.sort()
        n = len(nums)
        dp = [[x] for x in nums]
        best = []

        for i in range(n):
            for j in range(i):
                if nums[i] % nums[j] == 0 and len(dp[j]) + 1 > len(dp[i]):
                    dp[i] = dp[j] + [nums[i]]

            if len(dp[i]) > len(best):
                best = dp[i]

        return best


sol = Solution()

print(sol.largestDivisibleSubset([1, 2, 3]))
print(sol.largestDivisibleSubset([1, 2, 4, 8]))
print(sol.largestDivisibleSubset([3, 4, 16, 8]))
print(sol.largestDivisibleSubset([2, 3, 5, 7]))
print(sol.largestDivisibleSubset([1]))
print(sol.largestDivisibleSubset([1, 2, 4, 8, 16]))
print(sol.largestDivisibleSubset([4, 8, 10, 240]))
print(sol.largestDivisibleSubset([2, 4, 6, 12, 24]))
print(sol.largestDivisibleSubset([5, 10, 20, 25, 50, 100]))
print(sol.largestDivisibleSubset([1, 1, 2, 2, 4]))