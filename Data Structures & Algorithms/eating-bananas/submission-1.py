import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        while l <=r:
            m = (l+r)//2

            sum = 0
            for pile in piles:
                sum += math.ceil(pile/m)
            
            if sum> h:
                l = m+1
            
            else:
                ans = m
                r= m-1
            
        return ans
