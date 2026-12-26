
class Solution(object):
    def countDistinct(self, nums, k, p):
        n = len(nums)
        seen = set()

        for i in range(n):
            div_count = 0
            current = []

            for j in range(i, n):
                if nums[j] % p == 0:
                    div_count += 1

                if div_count > k:
                    break

                current.append(nums[j])
                seen.add(tuple(current))

        return len(seen)


s = Solution()

print(s.countDistinct([2, 3, 3, 2, 2], 2, 2))
print(s.countDistinct([1, 2, 3, 4], 4, 1))
print(s.countDistinct([1, 2, 3, 4], 0, 2))
print(s.countDistinct([5, 5, 5], 1, 5))
print(s.countDistinct([1, 1, 1], 2, 2))
print(s.countDistinct([2, 4, 6], 0, 2))
