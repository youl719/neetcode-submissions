class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        anagrams = defaultdict(list)
        for s in strs:
            char_ord = [0]*26 
            for char in s:
                char_ord[ord(char)-ord('a')] +=1 
            anagrams[tuple(char_ord)].append(s)
        return list(anagrams.values())
                
        