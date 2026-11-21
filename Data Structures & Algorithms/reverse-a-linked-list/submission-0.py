# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        nodes = []
        curr = head
        while curr:
            nodes.append(curr)
            curr = curr.next

        for i in reversed(range(len(nodes))):
            if i-1 < 0:
                nodes[i].next = None
            else:
                nodes[i].next = nodes[i-1]
        head = nodes[-1]
        return head
