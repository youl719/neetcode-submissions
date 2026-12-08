class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l,r = 0,0
        char_count = [0]*26 
        max_freq = 0 
        sol = 0
        while r<len(s):
            char_count[ord(s[r])-ord('A')] +=1
            max_freq =  max(char_count[ord(s[r])-ord('A')],max_freq)
            while max_freq < (r-l+1-k):
                char_count[ord(s[l])-ord('A')]-=1
                l+=1 

            sol = max(r-l+1, sol)
            r+=1 
        
        return sol