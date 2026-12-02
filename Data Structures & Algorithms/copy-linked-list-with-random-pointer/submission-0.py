"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head: return None
        
        cur= head
        while cur:
            copy_node = Node(cur.val, cur.next, None)
            cur.next = copy_node
            cur = copy_node.next
        
        cur = head
        prev = head
        while cur:
            copied_node = cur.next
            prev.next = copied_node
            copied_node.random = cur.random.next if cur.random else None
            prev = copied_node
            cur = cur.next.next
            
        return head.next