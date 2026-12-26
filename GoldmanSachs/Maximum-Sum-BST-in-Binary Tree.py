
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution(object):

    def maxSumBST(self, root):
        self.ans = 0

        def dfs(node):
            if not node:
                return True, 10**9, -10**9, 0

            l_bst, l_min, l_max, l_sum = dfs(node.left)
            r_bst, r_min, r_max, r_sum = dfs(node.right)

            if l_bst and r_bst and l_max < node.val < r_min:
                cur_sum = l_sum + r_sum + node.val

                if cur_sum > self.ans:
                    self.ans = cur_sum

                cur_min = node.val if l_min > node.val else l_min
                cur_max = node.val if r_max < node.val else r_max

                return True, cur_min, cur_max, cur_sum

            return False, 0, 0, 0

        dfs(root)
        return self.ans


root1 = TreeNode(1)
root1.left = TreeNode(4)
root1.right = TreeNode(3)
root1.left.left = TreeNode(2)
root1.left.right = TreeNode(4)
root1.right.left = TreeNode(2)
root1.right.right = TreeNode(5)
root1.right.right.left = TreeNode(4)
root1.right.right.right = TreeNode(6)

root2 = TreeNode(4)
root2.left = TreeNode(3)
root2.left.left = TreeNode(1)
root2.left.right = TreeNode(2)

root3 = TreeNode(-4)
root3.left = TreeNode(-2)
root3.right = TreeNode(-5)

root4 = TreeNode(2)
root4.left = TreeNode(1)
root4.right = TreeNode(3)

root5 = TreeNode(5)
root5.left = TreeNode(4)
root5.right = TreeNode(8)
root5.left.left = TreeNode(3)
root5.right.left = TreeNode(6)
root5.right.right = TreeNode(3)

s = Solution()

print(s.maxSumBST(root1))
print(s.maxSumBST(root2))
print(s.maxSumBST(root3))
print(s.maxSumBST(root4))
print(s.maxSumBST(root5))
