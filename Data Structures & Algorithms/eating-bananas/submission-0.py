import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def getTime(rate):
            return sum([math.ceil(i / rate) for i in piles])
        l = 1
        r = max(piles)
        while l < r:
            mid = (l + r) // 2
            mid_time = getTime(mid)
            if mid_time > h:
                l = mid + 1
                mid = (l + r) // 2
            else:
                r = mid
                mid = (l + r) // 2
        return r