
class Solution(object):
    def numberOfWays(self, startPos, endPos, k):
        mod = 10**9 + 7
        d = abs(endPos - startPos)

        if d > k or (k - d) % 2 != 0:
            return 0

        r = (k - d) // 2

        if r > k - r:
            r = k - r

        dp = [0] * (r + 1)
        dp[0] = 1

        for i in range(1, k + 1):
            upper = r if i > r else i

            for j in range(upper, 0, -1):
                dp[j] = (dp[j] + dp[j - 1]) % mod

        return dp[r]


s = Solution()

print(s.numberOfWays(1, 2, 3))
print(s.numberOfWays(2, 5, 10))
print(s.numberOfWays(1, 1, 2))
print(s.numberOfWays(1, 5, 3))
print(s.numberOfWays(3, 3, 0))
print(s.numberOfWays(1, 4, 5))
print(s.numberOfWays(5, 1, 4))
print(s.numberOfWays(0, 0, 4))
