# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        res = []
        def inOrder(root) -> int:
            if root:
                left_res = inOrder(root.left)
                if left_res is not None:
                    return left_res
                res.append(root.val)
                if len(res)== k:
                    return res[-1]
                right_res = inOrder(root.right)
                if right_res is not None:
                    return right_res
            
        return inOrder(root)