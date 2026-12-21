# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        result = 0

        def helper(root, max):
            nonlocal result
            if root:
                if root.val >= max:
                    result += 1
                    max = root.val
                helper(root.left, max)
                helper(root.right, max)
        
        helper(root, float('-inf'))
        return result


        