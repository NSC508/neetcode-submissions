import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heap = []
        for stone in stones:
            heapq.heappush(heap, -stone)
        while len(heap) >= 2:
            print(heap)
            stone1 = -heapq.heappop(heap)
            stone2 = -heapq.heappop(heap)
            result = abs(stone1 - stone2)
            heapq.heappush(heap, -result)
        print(heap)
        return -heap[0]
        