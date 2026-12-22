import heapq
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        if len(nums) <= k:
            return [max(nums)]
        l = 0
        r = k - 1
        result = []
        q = []
        heapq.heapify(q)
        for i in range(0, k):
            heapq.heappush(q, (-nums[i], i))
        result.append(-q[0][0])
        while r < len(nums) - 1:
            l += 1
            r += 1
            heapq.heappush(q, (-nums[r], r))
            while q[0][1] < l:
                heapq.heappop(q)  
            result.append(-q[0][0])
        return result