class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # do binary search on the rows then binary search on the elements in the selected row
        l = 0
        h = len(matrix) - 1
        row = -1
        while l <= h and row == -1:
            m = (l + h) // 2
            if target > matrix[m][-1]:
                l = m + 1
            elif target < matrix[m][0]:
                h = m - 1
            else:
                row = m
        l = 0
        h = len(matrix[m]) - 1
        while l <= h:
            n = (l + h) // 2
            if target > matrix[m][n]:
                l = n + 1
            elif target < matrix[m][n]:
                h = n - 1
            else:
                return True
        return False



