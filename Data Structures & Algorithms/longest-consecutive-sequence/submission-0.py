class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dict = {}
        for num in nums:
            dict[num]=1 
        longest_seq = 0 
        for element in dict:
            if dict[element] ==0:
                continue
            current_seq = 0
            key = element
            while key in dict:
                dict[key]=0
                current_seq +=1
                key +=1 
            longest_seq = max(longest_seq, current_seq)
        
        return longest_seq