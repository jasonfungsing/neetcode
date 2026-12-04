# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
from itertools import count

class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        nodes = []
        counter = count()
        for n in lists:
            if n:
                heapq.heappush(nodes, (n.val,next(counter), n))
        dummy = ListNode()
        prev = dummy
        while nodes:
            smallest = heapq.heappop(nodes)
            prev.next = smallest[2]
            prev = smallest[2]
            if smallest[2].next:
                newNode = smallest[2].next
                heapq.heappush(nodes, (newNode.val,next(counter), newNode))
            
            
        
        return dummy.next
        