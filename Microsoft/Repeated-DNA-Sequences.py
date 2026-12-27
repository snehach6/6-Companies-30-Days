class Solution(object):
    def findRepeatedDnaSequences(self, s):
        seen = {}
        ans = []

        for i in range(len(s) - 9):
            sub = s[i:i+10]

            if sub in seen:
                if seen[sub] == 1:
                    ans.append(sub)
                seen[sub] += 1
            else:
                seen[sub] = 1

        return ans


sol = Solution()

print(sol.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"))
print(sol.findRepeatedDnaSequences("AAAAAAAAAAAAA"))
print(sol.findRepeatedDnaSequences("ACGTACGTAC"))
print(sol.findRepeatedDnaSequences("AAAAAGGGGGAAAAAGGGGG"))
print(sol.findRepeatedDnaSequences("ACGTACGTACGTACGTACGT"))
print(sol.findRepeatedDnaSequences("ABCDEFGHIJ"))
print(sol.findRepeatedDnaSequences(""))