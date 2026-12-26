
class Solution(object):

    def minMoves2(self, nums):
        nums.sort()
        moves = 0
        left = 0
        right = len(nums) - 1

        while left < right:
            moves += nums[right] - nums[left]
            left += 1
            right -= 1

        return moves


s = Solution()

print(s.minMoves2([1, 2, 3]))
print(s.minMoves2([1, 10, 2, 9]))
print(s.minMoves2([1, 0, 0, 8, 6]))
print(s.minMoves2([5]))
print(s.minMoves2([1, 1, 1, 1]))
print(s.minMoves2([1, 2, 3, 4, 5]))
print(s.minMoves2([10, 20]))
