# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        list_nums = []

        while head:
            list_nums.append(head.val)
            head = head.next

        if len(list_nums) == 1:
            return True

        l = 0
        r = len(list_nums) - 1

        while l < r:
            if list_nums[l] != list_nums[r]:
                return False
            l += 1
            r -= 1

        return True