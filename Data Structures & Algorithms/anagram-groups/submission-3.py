class Solution:
    from collections import defaultdict 
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group= defaultdict(list)
        for s in strs:
            count = [0]*26
            for char in s:
                count[ord(char)-ord('a')]+=1

            key = tuple(count)
            group[key].append(s)

        return list(group.values())
