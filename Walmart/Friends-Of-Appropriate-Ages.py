class Solution(object):
    def numFriendRequests(self, ages):
        count = [0] * 121

        for age in ages:
            count[age] += 1

        total = 0

        for a in range(1, 121):
            for b in range(1, a + 1):
                if b * 2 <= a + 14:
                    continue

                if a == b:
                    total += count[a] * (count[a] - 1)
                else:
                    total += count[a] * count[b]

        return total


sol = Solution()

print(sol.numFriendRequests([16, 16]))                  # 2
print(sol.numFriendRequests([16, 17, 18]))              # 2
print(sol.numFriendRequests([20, 30, 100, 110, 120]))   # 3
print(sol.numFriendRequests([20, 20, 20]))              # 6
print(sol.numFriendRequests([14, 14, 14]))              # 0
print(sol.numFriendRequests([15, 16, 17, 18]))          # 2
print(sol.numFriendRequests([100, 100, 100]))           # 6
print(sol.numFriendRequests([10, 20, 30]))              # 0
print(sol.numFriendRequests([101, 102, 103]))           # 6
print(sol.numFriendRequests([16, 16, 17, 18, 18]))      # 8