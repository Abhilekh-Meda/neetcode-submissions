class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = []
        for point in points:
            dist.append(self.distance(point))
        self.quicksort(dist, points, 0, len(points)-1)
        return points[:k]
    
    def distance(self, point):
        return ((point[0])**2 + (point[1])**2)**0.5
    
    def quicksort(self, dist, points, s, e):
        if (e - s + 1) <= 1:
            return points
        pivot = dist[e]
        points_pivot = points[e]
        left = s
        for i in range(s, e):
            if dist[i] < pivot:
                tmp = dist[left]
                dist[left] = dist[i]
                dist[i] = tmp
                point_tmp = points[left]
                points[left] = points[i]
                points[i] = point_tmp
                left += 1
        dist[e] = dist[left]
        dist[left] = pivot
        points[e] = points[left]
        points[left] = points_pivot
        self.quicksort(dist, points, s, left-1)
        self.quicksort(dist, points, left+1, e)