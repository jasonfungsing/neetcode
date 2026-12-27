# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        res = root.val

        def helper(root) -> int:
            nonlocal res
            if not root:
                return 0
            
            leftMax = max(0, helper(root.left))
            rightMax = max(0, helper(root.right))
            res = max(res, leftMax + root.val + rightMax)

            return max(root.val + leftMax, root.val + rightMax)

        helper(root)
        return res
            

        