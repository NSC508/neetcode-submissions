class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}
        for index, value in enumerate(nums):
            if value in freqs:
                freqs[value] += 1
            else:
                freqs[value] = 1
        
        elements = [[] for i in range(len(nums) + 1)]
        for i in freqs.keys():
            freq = freqs[i]
            elements[freq].append(i)
        
        ret = []
        for index, value in enumerate(elements[::-1]):
            if value != []:
                for i in value:
                    ret.append(i)
                    if len(ret) == k:
                        return ret
