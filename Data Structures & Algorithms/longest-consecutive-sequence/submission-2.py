class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        max_seq = 0
        for num in num_set:
            if num-1 in num_set:
                continue
            current_seq = 1
            while num+1 in num_set:
                current_seq +=1 
                num += 1 
            
            max_seq = max(max_seq,current_seq)
        
        return max_seq