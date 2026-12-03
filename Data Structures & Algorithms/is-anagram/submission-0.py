from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dict_1= defaultdict(int)
        dict_2=defaultdict(int)
        for i in s:
            dict_1[i] += 1
        for j in t:
            dict_2[j] += 1 
        if dict_1 == dict_2:
            return True
        else:
            return False 

