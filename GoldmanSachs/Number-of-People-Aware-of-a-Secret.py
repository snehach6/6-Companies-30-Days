
class Solution(object):
    def peopleAwareOfSecret(self, n, delay, forget):
        mod = 10**9 + 7
        dp = [0] * (n + 1)
        dp[1] = 1
        share = 0

        for day in range(2, n + 1):
            if day - delay >= 1:
                share = (share + dp[day - delay]) % mod

            if day - forget >= 1:
                share = (share - dp[day - forget] + mod) % mod

            dp[day] = share

        ans = 0
        for day in range(n - forget + 1, n + 1):
            ans = (ans + dp[day]) % mod

        return ans


s = Solution()

print(s.peopleAwareOfSecret(6, 2, 4))
print(s.peopleAwareOfSecret(4, 1, 3))
print(s.peopleAwareOfSecret(1, 1, 2))
print(s.peopleAwareOfSecret(10, 2, 5))
print(s.peopleAwareOfSecret(20, 3, 7))
print(s.peopleAwareOfSecret(5, 2, 4))
