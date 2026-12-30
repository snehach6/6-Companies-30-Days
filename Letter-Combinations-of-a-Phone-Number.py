
class Solution(object):
    def letterCombinations(self, digits):
        if not digits:
            return []

        mp = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        ans = []
        path = []

        def dfs(i):
            if i == len(digits):
                ans.append("".join(path))
                return

            for ch in mp[digits[i]]:
                path.append(ch)
                dfs(i + 1)
                path.pop()

        dfs(0)
        return ans


# Test cases
s = Solution()

print("Test Case 1:", s.letterCombinations("23"))

print("Test Case 2:", s.letterCombinations(""))

print("Test Case 3:", s.letterCombinations("2"))

print("Test Case 4:", s.letterCombinations("79"))

print("Test Case 5:", s.letterCombinations("234"))

