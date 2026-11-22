# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        #iterative version
        if not head:
            return head

        prev, curr = None, head
        while curr:
            tmp_nxt = curr.next
            curr.next = prev
            prev = curr
            curr = tmp_nxt
        head = prev
        return head
