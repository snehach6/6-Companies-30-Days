
import random

class Solution(object):

    def __init__(self, m, n):
        self.m, self.n = m, n
        self.total = m * n
        self.rem = self.total
        self.mp = {}

    def flip(self):
        self.rem -= 1
        r = random.randint(0, self.rem)
        idx = self.mp.get(r, r)
        self.mp[r] = self.mp.get(self.rem, self.rem)
        return [idx // self.n, idx % self.n]

    def reset(self):
        self.rem = self.total
        self.mp = {}


# Test cases

obj = Solution(2, 3)

print("Test Case 1:")
print(obj.flip())
print(obj.flip())
print(obj.flip())

# After 3 flips, all returned coordinates must be different.

print("\nTest Case 2:")
obj.reset()
print("After reset:")
print(obj.flip())

print("\nTest Case 3:")
obj = Solution(1, 2)
print(obj.flip())
print(obj.flip())

# Both coordinates must be different.

print("\nTest Case 4:")
obj.reset()
print(obj.flip())
