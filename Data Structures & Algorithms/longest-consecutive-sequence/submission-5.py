class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashSet = set()
        for num in nums:
            hashSet.add(num)
        
        if not hashSet:
            return 0
        max_length = 1
        for element in hashSet:
            if element -1 in hashSet:
                continue
            cur_length =1
            while element +1 in hashSet:
                cur_length +=1 
                element +=1 
                max_length = max(cur_length, max_length)
        
        return max_length