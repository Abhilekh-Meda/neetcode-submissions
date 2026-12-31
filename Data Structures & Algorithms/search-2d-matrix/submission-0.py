class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # flatten and then do binary search
        arr = []
        for row in matrix:
            for n in row:
                arr.append(n)
            
        l = 0
        h = len(arr) - 1
        while l <= h:
            m = (l + h) // 2
            if target > arr[m]:
                l = m + 1
            elif target < arr[m]:
                h = m - 1
            else:
                return True
        return False