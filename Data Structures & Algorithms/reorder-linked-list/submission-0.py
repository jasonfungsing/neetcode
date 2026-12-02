# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        end = slow.next
        prev = None
        slow.next = None

        while end:
            next = end.next
            end.next = prev
            prev = end
            end = next

        first, second = head, prev
        while second:
            n1 = first.next
            n2 = second.next
            first.next = second
            second.next = n1
            first, second = n1, n2