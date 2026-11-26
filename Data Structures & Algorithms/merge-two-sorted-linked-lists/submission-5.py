# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = nextw

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head1 = list1
        head2 = list2
        merged = ListNode(-1) #dummy
        merged_tail = merged

        while head1 and head2:
            if head1.val <= head2.val:
                merged_tail.next = head1
                merged_tail = head1
                head1 = head1.next
                merged_tail.next = None
            elif head1.val > head2.val:
                merged_tail.next = head2
                merged_tail = head2
                head2 = head2.next
                merged_tail.next = None
        if head1:
            merged_tail.next = head1
        if head2:
            merged_tail.next = head2

        return merged.next