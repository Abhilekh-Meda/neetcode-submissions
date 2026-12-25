# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def mergeSort(self, pairs: List[Pair]) -> List[Pair]:
        return self.mergeSortHelper(pairs, 0 , len(pairs) - 1)

    def mergeSortHelper(self, pairs, s, e):
        if e - s + 1 <= 1:
            return pairs
    
        m = (s + e) // 2
        self.mergeSortHelper(pairs, s, m)
        self.mergeSortHelper(pairs, m+1, e)
        
        self.merge(pairs, s, m, e)
        
        return pairs
    
    def merge(self, pairs, s, m, e):
        left = pairs[s:m+1]
        right = pairs[m+1:e+1]
        i_left = 0
        i_right = 0
        k = s
        while i_left < len(left) and i_right < len(right):
            if left[i_left].key <= right[i_right].key:
                pairs[k] = left[i_left]
                i_left += 1
            else:
                pairs[k] = right[i_right]
                i_right += 1
            k += 1
        while i_left < len(left):
            pairs[k] = left[i_left]
            i_left += 1
            k += 1
        while i_right < len(right):
            pairs[k] = right[i_right]
            i_right += 1
            k += 1
