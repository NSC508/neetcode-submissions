class Solution:
    def trap(self, height: List[int]) -> int:
        r = [0]
        l = [0]
        w = [0] * len(height)
        maxl = height[0]
        for value in height[1:- 1]:
            l.append(maxl)
            maxl = max(maxl, value)
        l.append(0)
        maxr = height[-1]
        reverse = height[1:- 1][::-1]
        for value in reverse:
            r.append(maxr)
            maxr = max(maxr, value)
        r.append(0)
        r = r[::-1]

        for index, value in enumerate(w):
            w[index] = max(w[index], min(l[index], r[index]) - height[index])
        
        return(sum(w))