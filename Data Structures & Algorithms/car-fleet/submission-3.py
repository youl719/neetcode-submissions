class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        original_pos_speed  = dict()
        for index, pos in enumerate(position):
            original_pos_speed[pos] = speed[index]
 
        sorted_pos = sorted(position)
        sorted_speed = []
        for pos in sorted_pos:
            sorted_speed.append(original_pos_speed[pos])

        fleets = 0 
        max_time =0 
        for i in range(len(sorted_pos)-1,-1,-1):
            curr_pos = sorted_pos[i]
            curr_speed =sorted_speed[i]
            curr_time = (target-curr_pos)/curr_speed
           
          
            if curr_time > max_time:
                fleets +=1 
                
            max_time = max(max_time, curr_time)
                

        return fleets

