class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashSet = set()
        l,r =0,0
        cur_len =0  
        max_len = 0 
        while r<len(s):
            while s[r] in hashSet:
                hashSet.remove(s[l])
                cur_len -=1
                l+=1 
            hashSet.add(s[r])
            cur_len +=1 
            max_len = max(cur_len, max_len)
            r+=1
        return max_len

# "z", cur_len = 0 , hashSet= {}
#"z", cur_len = 1 , hashSet= {"z'"} , max_len = 1 
# 'zx', cur_len =2 ,hashset={'z','x'}