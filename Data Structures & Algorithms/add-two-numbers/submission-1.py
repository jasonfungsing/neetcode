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
        while l1 or l2:
            l1v, l2v = (l1.val if l1 else 0), (l2.val if l2 else 0)
            total = extra + l1v + l2v
            extra, remainder = divmod(total, 10)
            cur.next = ListNode(remainder, None)
            cur = cur.next
            l1, l2 = (l1.next if l1 else None), (l2.next if l2 else None)
        if extra != 0:
            cur.next = ListNode(extra)
        return dummy.next