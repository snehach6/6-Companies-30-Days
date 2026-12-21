
class Solution(object):

    def combinationSum3(self, k, n):
        ans = []
        path = []

        def dfs(start, rem):
            if len(path) == k:
                if rem == 0:
                    ans.append(path[:])
                return

            for num in range(start, 10):
                if num > rem:
                    break

                path.append(num)
                dfs(num + 1, rem - num)
                path.pop()

        dfs(1, n)
        return ans


# Test cases
s = Solution()

print(s.combinationSum3(3, 7))

print(s.combinationSum3(3, 9))

print(s.combinationSum3(4, 1))

print(s.combinationSum3(3, 2))

print(s.combinationSum3(2, 18))

