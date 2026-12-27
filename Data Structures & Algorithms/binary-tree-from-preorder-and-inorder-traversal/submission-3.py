# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inorder_map = {val:i for i, val in enumerate(inorder)}
        pre_idx = 0

        def helper(left, right) -> TreeNode| None:
            nonlocal pre_idx
            if left > right:
                return None
            root_val = preorder[pre_idx]
            pre_idx += 1
            root = TreeNode(root_val)
            root_idx = inorder_map[root.val]
            root.left = helper(left, root_idx - 1)
            root.right = helper(root_idx + 1, right)
            return root
        return helper(0, len(inorder) - 1)