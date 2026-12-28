# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        arr = []
        for node in lists:
            curr = node
            while curr:
                arr.append(curr.val)
                curr = curr.next
        self.mergeSort(arr, 0, len(arr)-1)

        prev = None
        curr = None
        head = None
        for n in arr:
            if prev == None:
                curr = ListNode(n)
                head = curr
                prev = curr
            else:
                curr = ListNode(n)
                prev.next = curr
                prev = curr
        return head 
        

    
    def mergeSort(self, arr, s, e):
        if (e - s + 1) <= 1:
            return arr
        m = (s + e) // 2
        self.mergeSort(arr, s, m)
        self.mergeSort(arr, m+1, e)
        self.merge(arr, s, m, e)
    
    def merge(self, arr, s, m, e):
        left = arr[s:m+1]
        right = arr[m+1:e+1]
        i = 0
        j = 0
        k = s
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1


