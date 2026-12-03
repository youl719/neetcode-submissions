import math
class Solution:
   
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        while l<=r:
            m = (l+r)//2
            eating_time = 0

            for x in piles:
                eating_time += math.ceil(x/m)

            if eating_time > h:
                l = m+1 

            else:
                ans = m 
                r = m-1 
                
                
        return ans
        
