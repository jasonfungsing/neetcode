# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:

        def helper(a: TreeNode | None, b: TreeNode | None) -> bool:
            if not a or not b:
                return a is b
            else:
                if a.val == b.val:
                    return helper(a.left, b.left) and helper(a.right, b.right)
                else:
                    return False
        if not root:
            return False
        if helper(root, subRoot):
            return True
                
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)