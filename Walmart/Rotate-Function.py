class Solution(object):
    def maxRotateFunction(self, nums):
        n = len(nums)
        total = 0
        curr = 0

        for i in range(n):
            total += nums[i]
            curr += i * nums[i]

        best = curr

        for k in range(1, n):
            curr = curr + total - n * nums[n-k]
            if curr > best:
                best = curr

        return best


sol = Solution()

print(sol.maxRotateFunction([4, 3, 2, 6]))       # 26
print(sol.maxRotateFunction([100]))             # 0
print(sol.maxRotateFunction([1, 2, 3, 4, 5]))   # 40
print(sol.maxRotateFunction([1, 1, 1, 1]))      # 6
print(sol.maxRotateFunction([0, 0, 0]))         # 0
print(sol.maxRotateFunction([-1, -2, -3]))      # -5
print(sol.maxRotateFunction([5, 4, 3, 2, 1]))   # 20
print(sol.maxRotateFunction([10, 20]))          # 10
print(sol.maxRotateFunction([2, 4, 6, 8]))      # 40
print(sol.maxRotateFunction([7, 3, 9, 1]))      # 46