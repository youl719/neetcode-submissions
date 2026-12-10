class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n  = len(temperatures)
        res = [0]*n
        hottest = 0 

        for curr_day in range(n-1,-1, -1):
            current_temp = temperatures[curr_day]
            if current_temp >= hottest:
                hottest = current_temp
                continue 

            days = 1 
            while temperatures[curr_day+days] <= current_temp:
                days += res[curr_day+days]

            res[curr_day] = days 

        return res   
