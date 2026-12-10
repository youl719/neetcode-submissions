class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        answer  = [0] *n 
        hottest = 0 

        for curr_day in range (n-1, -1 ,-1):
            curr_temp = temperatures[curr_day]
        
            if curr_temp >= hottest:
                hottest = curr_temp
                continue 
            
            days = 1 
            while temperatures[curr_day+days] <= curr_temp:
                days += answer[curr_day + days]
            
            answer[curr_day] = days
        
        return answer