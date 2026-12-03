from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_grouping = defaultdict(list)
        for s in strs:
            char_count = [0]*26
            for char in s:
                char_count[ord(char)-ord("a")] += 1

            anagram_grouping[tuple(char_count)].append(s)
        return list(anagram_grouping.values())
        
        


                