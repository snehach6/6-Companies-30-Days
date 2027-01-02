class Solution(object):
    def isValidSerialization(self, preorder):
        nodes = preorder.split(',')
        slots = 1

        for node in nodes:
            if slots == 0:
                return False

            slots -= 1

            if node != '#':
                slots += 2

        return slots == 0


sol = Solution()

print(sol.isValidSerialization("9,3,4,#,#,1,#,#,2,#,6,#,#"))  # True
print(sol.isValidSerialization("1,#"))                         # False
print(sol.isValidSerialization("9,#,#,1"))                     # False
print(sol.isValidSerialization("#"))                           # True
print(sol.isValidSerialization("1,#,#"))                       # True
print(sol.isValidSerialization("1,2,#,#,#"))                   # True
print(sol.isValidSerialization("1,#,#,#"))                     # False
print(sol.isValidSerialization("1,2,#"))                       # False
print(sol.isValidSerialization("1,2,3,#,#,#,#"))               # True
print(sol.isValidSerialization("1,#,2,#,#"))                   # True