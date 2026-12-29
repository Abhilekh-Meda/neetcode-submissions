class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        self.quickSelect(points, 0, len(points)-1, k)
        return points[:k]

    def dist(self, point):
        return point[0]**2 + point[1]**2
    
    def quickSelect(self, points, s, e, k):
        if (e - s + 1) <= 1:
            return
        pivot = points[e]
        left = s
        for i in range(s, e):
            if self.dist(points[i]) < self.dist(pivot):
                tmp = points[left]
                points[left] = points[i]
                points[i] = tmp
                left += 1
        points[e] = points[left]
        points[left] = pivot
        if left == k-1:
            return
        if left < k - 1:
            self.quickSelect(points, left+1, e, k)
        if left > k - 1:
            self.quickSelect(points, s, left-1, k)
        
