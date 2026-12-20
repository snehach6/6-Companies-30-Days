
class Solution(object):

    def smallestTrimmedNumbers(self, nums, queries):
        ans = []

        for k, trim in queries:
            pairs = []

            for i in range(len(nums)):
                trimmed = nums[i][-trim:]
                pairs.append((trimmed, i))

            pairs.sort()
            ans.append(pairs[k - 1][1])

        return ans


# -------------------------
# Test Cases
# -------------------------

solution = Solution()

# Test Case 1
nums1 = ["102", "473", "251", "814"]
queries1 = [[1, 1], [2, 3], [4, 2], [1, 2]]

# Test Case 2
nums2 = ["24", "37", "96", "04"]
queries2 = [[2, 1], [2, 2]]

print("Test Case 1:", solution.smallestTrimmedNumbers(nums1, queries1))
print("Test Case 2:", solution.smallestTrimmedNumbers(nums2, queries2))
