class Solution(object):
    def squareFreeSubsets(self, nums):
        MOD = 10**9 + 7
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

        dp = [0] * 1024
        dp[0] = 1

        for x in nums:
            mask = 0
            valid = True
            temp = x

            for i in range(10):
                p = primes[i]
                if temp % (p * p) == 0:
                    valid = False
                    break
                if temp % p == 0:
                    mask |= (1 << i)
                    temp //= p

            if not valid:
                continue

            for m in range(1023, -1, -1):
                if (m & mask) == 0:
                    new_m = m | mask
                    dp[new_m] = (dp[new_m] + dp[m]) % MOD

        total = 0
        for count in dp:
            total = (total + count) % MOD

        return (total - 1) % MOD


sol = Solution()

print(sol.squareFreeSubsets([3, 4, 4, 5]))
print(sol.squareFreeSubsets([1]))
print(sol.squareFreeSubsets([2, 3, 5]))
print(sol.squareFreeSubsets([1, 2, 3]))
print(sol.squareFreeSubsets([2, 4, 6]))
print(sol.squareFreeSubsets([1, 1, 1]))
print(sol.squareFreeSubsets([2, 2, 2]))
print(sol.squareFreeSubsets([6, 10, 15]))
print(sol.squareFreeSubsets([30, 1, 2, 3]))
print(sol.squareFreeSubsets([4, 8, 9, 16]))