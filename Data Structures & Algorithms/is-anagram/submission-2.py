class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sdict, tdict = {},{}
        for i in s:
            sdict[i] = 1 + sdict.get(i,0)
        for j in t:
            tdict[j] = 1  +tdict.get(j,0)
        if sdict != tdict:
            return False
        return True
        