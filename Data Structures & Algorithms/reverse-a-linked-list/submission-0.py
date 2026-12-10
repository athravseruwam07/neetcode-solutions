# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = head
        while curr != None:
            if curr == prev:
                temp = curr.next
                curr.next = None
                curr = temp
            else:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
        return prev
            
    