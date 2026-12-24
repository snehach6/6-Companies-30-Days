
class Solution:
    def encode(self, s: str) -> str:
        n = len(s)
        out = []
        i = 0

        while i < n:
            ch = s[i]
            count = 0

            while i < n and s[i] == ch:
                i += 1
                count += 1

            out.append(ch)
            out.append(str(count))

        return "".join(out)


s = Solution()

print(s.encode("aaaabbbcc"))
print(s.encode("abcd"))
print(s.encode("a"))
print(s.encode("aaaaa"))
print(s.encode("aaabbbbaaaccc"))
print(s.encode(""))
print(s.encode("aabbccddeeff"))
