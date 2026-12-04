# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        extra = 0
        dummy = ListNode()
        cur = dummy
        p1, p2 = l1,l2
        while p1 or p2:
            p1v, p2v = (p1.val if p1 else 0), (p2.val if p2 else 0)
            total = extra + p1v + p2v
            extra, remainder = divmod(total, 10)
            cur.next = ListNode(remainder, None)
            cur = cur.next
            p1, p2 = (p1.next if p1 else None), (p2.next if p2 else None)
        if extra != 0:
            cur.next = ListNode(extra)
        return dummy.next