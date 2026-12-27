# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """
        res = []
        def helper(root):
            nonlocal res
            if root:
                res.append(str(root.val))
                helper(root.left)
                helper(root.right)
            else:
                res.append('null')
        helper(root)
        return ",".join(res)

    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        nodes = data.split(',')
        self.i = 0

        def helper():
            if self.i >= len(nodes) or nodes[self.i] == 'null':
                self.i += 1
                return None
            node = TreeNode(int(nodes[self.i]))
            self.i += 1
            node.left = helper()
            node.right = helper()
            return node

        return helper()

        