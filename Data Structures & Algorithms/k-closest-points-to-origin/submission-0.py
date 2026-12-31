import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if len(points) < k:
            return points
        heap = []
        distance_func = lambda x, y: math.sqrt((x)**2 + (y)**2)
        for point in points: 
            distance = distance_func(point[0], point[1])
            heapq.heappush(heap, (distance, point))
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
