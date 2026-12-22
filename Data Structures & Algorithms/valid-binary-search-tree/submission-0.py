# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        def helper(root, cmin, cmax) -> bool:
            isLeftValid = True
            isRightValid = True
            if root:
                if root.left:
                    if root.left.val >= root.val or root.left.val <= cmin:
                        return False
                if root.right:
                    if root.right.val <= root.val or root.right.val >= cmax:
                        return False
                isLeftValid = helper(root.left, cmin, root.val)
                isRightValid = helper(root.right, root.val, cmax)
        
            return isLeftValid and isRightValid
        
        return helper(root, float('-inf'), float('inf'))
            