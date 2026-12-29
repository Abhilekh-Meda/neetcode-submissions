class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        self.mergeSort(points, 0, len(points)-1)
        return points[:k]
        
    def dist(self, point):
        return point[0]**2 + point[1]**2
    
    
    def mergeSort(self, arr, s, e):
        if e - s + 1 <= 1:
            return arr
        
        m = (e + s) // 2
        self.mergeSort(arr, s, m)
        self.mergeSort(arr, m+1, e)
        
        return self.merge(arr, s, m, e)
    
    def merge(self, arr, s, m, e):
        out = []
        i = 0
        j = 0
        left = arr[s:m+1]
        right = arr[m+1:e+1]
        while i<len(left) and j<len(right):
            if self.dist(left[i]) <= self.dist(right[j]):
                out.append(left[i])
                i += 1
            else:
                out.append(right[j])
                j += 1
        while i < len(left):
            out.append(left[i])
            i += 1
        while j < len(right):
            out.append(right[j])
            j += 1
        arr[s:e+1] = out
        
