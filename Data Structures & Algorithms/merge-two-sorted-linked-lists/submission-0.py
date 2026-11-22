# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        curr1 = list1
        curr2 = list2
        merged = ListNode(-1) #dummy node
        merged_tail = merged
        while curr1 and curr2:
            if curr1.val <= curr2.val:
                # add this as a tail to merged
                curr = merged
                while curr.next:
                    curr = curr.next
                curr.next = curr1
                merged_tail = curr1
                #move the curr pointer forward by one
                curr1 = curr1.next
                curr.next.next = None
                
                
            elif curr1.val > curr2.val:
                curr = merged
                while curr.next:
                    curr = curr.next
                curr.next = curr2
                merged_tail = curr2
                curr2 = curr2.next
                curr.next.next = None
                
        if curr1:
            merged_tail.next = curr1
        if curr2:
            merged_tail.next = curr2
        return merged.next
