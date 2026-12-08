class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)> len(s2):
            return False
            
        s1_list = [0]*26
        for char in s1:
            s1_list[ord(char)-ord('a')] +=1 
        
        l,r = 0,0
        cur_list = [0]*26
        while r<len(s2):
            while (r-l+1)> len(s1):
                cur_list[ord(s2[l])-ord('a')]-=1
                l+=1 

            cur_list[ord(s2[r])-ord('a')]+=1 
            if s1_list == cur_list:
                return True

            r+=1
        
        return False