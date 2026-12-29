class Solution(object):
    def maxProduct(self, s):
        n = len(s)
        ans = [0]

        def is_pal(t):
            lo = 0
            hi = len(t) - 1
            while lo < hi:
                if t[lo] != t[hi]:
                    return False
                lo += 1
                hi -= 1
            return True

        def dfs(i, p1, p2):
            if i == n:
                if is_pal(p1) and is_pal(p2):
                    prod = len(p1) * len(p2)
                    if prod > ans[0]:
                        ans[0] = prod
                return

            dfs(i + 1, p1, p2)
            dfs(i + 1, p1 + s[i], p2)
            dfs(i + 1, p1, p2 + s[i])

        dfs(0, "", "")
        return ans[0]