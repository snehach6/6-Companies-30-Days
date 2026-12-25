
class Solution(object):
    def findTheWinner(self, n, k):
        ans = 0
        for i in range(2, n + 1):
            ans = (ans + k) % i
        return ans + 1


s = Solution()

print(s.findTheWinner(5, 2))
print(s.findTheWinner(6, 5))
print(s.findTheWinner(1, 1))
print(s.findTheWinner(2, 1))
print(s.findTheWinner(5, 3))
print(s.findTheWinner(10, 3))
print(s.findTheWinner(7, 7))
