# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        result = []

        def helper(root, level):
            nonlocal result
            if root:
                if root.left:
                    if len(result) -1 < level:
                        result.append(root.left.val)
                    else:
                        result[level] = root.left.val
                if root.right:
                    if len(result) -1 < level:
                        result.append(root.right.val)
                    else:
                        result[level] = root.right.val
                
                helper(root.left, level + 1)
                helper(root.right, level + 1)
                

        if root:
            result.append(root.val)
            helper(root, 1)
        
        return result
        