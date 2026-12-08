class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_rate = 1 
        max_rate = max(piles)
        
        
        while min_rate != max_rate:
            cur_rate = min_rate + (max_rate-min_rate)//2  
            hours = 0 
            for pile in piles:
                hours += (pile + cur_rate - 1) // cur_rate
            
            if hours <= h:
                max_rate = cur_rate 
            else:
                min_rate =cur_rate +1
        
        return min_rate