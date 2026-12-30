class Solution(object):
    def maxSubsequence(self, nums, k):
        pairs = []

        for i in range(len(nums)):
            pairs.append((nums[i], i))

        pairs.sort(key=lambda x: x[0], reverse=True)

        top_k = pairs[:k]
        top_k.sort(key=lambda x: x[1])

        result = []
        for val, idx in top_k:
            result.append(val)

        return result


sol = Solution()

print(sol.maxSubsequence([2, 1, 3, 3], 2))
print(sol.maxSubsequence([-1, -2, 3, 4], 3))
print(sol.maxSubsequence([3, 4, 3, 3], 2))
print(sol.maxSubsequence([1, 2, 3, 4, 5], 3))
print(sol.maxSubsequence([5, 5, 5, 5], 2))
print(sol.maxSubsequence([-5, -2, -3, -1], 2))
print(sol.maxSubsequence([10], 1))
print(sol.maxSubsequence([7, 1, 8, 2, 9], 5))
print(sol.maxSubsequence([4, 4, 4, 4, 4], 3))