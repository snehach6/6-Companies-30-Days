class Solution(object):
    def numberOfSubarrays(self, nums, k):
        n = len(nums)
        count = [0] * (n + 1)
        count[0] = 1

        odd = 0
        ans = 0

        for x in nums:
            if x & 1:
                odd += 1

            if odd >= k:
                ans += count[odd - k]

            count[odd] += 1

        return ans


sol = Solution()

print(sol.numberOfSubarrays([1, 1, 2, 1, 1], 3))
print(sol.numberOfSubarrays([2, 4, 6], 1))
print(sol.numberOfSubarrays([2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2))
print(sol.numberOfSubarrays([1, 3, 5], 1))
print(sol.numberOfSubarrays([1, 2, 3, 4, 5], 2))
print(sol.numberOfSubarrays([2, 2, 2, 2], 0))
print(sol.numberOfSubarrays([1, 1, 1, 1], 4))
print(sol.numberOfSubarrays([2, 1, 2, 1, 2], 2))
print(sol.numberOfSubarrays([1], 1))
print(sol.numberOfSubarrays([2], 0))