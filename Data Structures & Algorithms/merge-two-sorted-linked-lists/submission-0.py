# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        start = ListNode()
        p = start
        while list1 and list2:
            if list1.val <= list2.val:
                p.next = list1
                p = list1
                list1 = list1.next
            else:
                p.next = list2
                p = list2
                list2 = list2.next
        p.next = list1 or list2
        return start.next