class Solution(object):
    def wiggleSort(self, nums):
        n = len(nums)
        vals = nums[:]
        vals.sort()

        idx = n - 1
        for i in range(1, n, 2):
            nums[i] = vals[idx]
            idx -= 1

        for i in range(0, n, 2):
            nums[i] = vals[idx]
            idx -= 1


sol = Solution()

nums = [1, 5, 1, 1, 6, 4]
sol.wiggleSort(nums)
print(nums)

nums = [1, 3, 2, 2, 3, 1]
sol.wiggleSort(nums)
print(nums)

nums = [1, 2, 3, 4, 5]
sol.wiggleSort(nums)
print(nums)

nums = [1, 1, 2, 2, 3, 3]
sol.wiggleSort(nums)
print(nums)

nums = [4, 5, 5, 6]
sol.wiggleSort(nums)
print(nums)

nums = [1]
sol.wiggleSort(nums)
print(nums)

nums = [2, 2, 2, 2]
sol.wiggleSort(nums)
print(nums)