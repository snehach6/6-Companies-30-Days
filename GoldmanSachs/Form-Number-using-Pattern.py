
class Solution:
    def minNumber(self, p: str) -> str:
        stack = []
        res = []
        n = len(p)

        for i in range(n + 1):
            stack.append(str(i + 1))
            if i == n or p[i] == 'I':
                while stack:
                    res.append(stack.pop())

        return "".join(res)


s = Solution()

print(s.minNumber("IIIDIDDD"))
print(s.minNumber("DDD"))
print(s.minNumber("I"))
print(s.minNumber("D"))
print(s.minNumber("IDID"))
print(s.minNumber("DDI"))
print(s.minNumber("III"))
