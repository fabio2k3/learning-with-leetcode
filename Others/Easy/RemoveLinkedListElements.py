# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        res = ListNode(0)
        current = res

        while head:
            if head.val != val:
                current.next = ListNode(head.val)
                current = current.next
            head = head.next

        return res.next

        