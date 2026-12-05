class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0,0
        char_Set = set()
        max_length = 0 
        while r < len(s):
            if s[r] in char_Set:
                while s[l] != s[r]:
                    char_Set.remove(s[l])
                    l+=1 
                l+=1 

            else:
                char_Set.add(s[r])
            max_length = max(max_length, r-l+1)
            r +=1 
        

        return max_length
        