class Solution(object):
    def equalSubstring(self, s, t, maxCost):
        n = len(s)
        left = 0
        cost = 0
        best = 0

        for right in range(n):
            diff = ord(s[right]) - ord(t[right])
            if diff < 0:
                diff = -diff
            cost += diff

            while cost > maxCost:
                rem = ord(s[left]) - ord(t[left])
                if rem < 0:
                    rem = -rem
                cost -= rem
                left += 1

            length = right - left + 1
            if length > best:
                best = length

        return best


sol = Solution()

print(sol.equalSubstring("abcd", "bcdf", 3))       # 3
print(sol.equalSubstring("abcd", "cdef", 3))       # 1
print(sol.equalSubstring("abcd", "acde", 0))       # 1
print(sol.equalSubstring("abcd", "abcd", 0))       # 4
print(sol.equalSubstring("abcd", "wxyz", 10))      # 0
print(sol.equalSubstring("krrgw", "zjxss", 19))    # 2
print(sol.equalSubstring("abcd", "bcde", 4))       # 4
print(sol.equalSubstring("aaaa", "bbbb", 4))       # 1
print(sol.equalSubstring("a", "z", 25))            # 1
print(sol.equalSubstring("abc", "xyz", 0))         # 0