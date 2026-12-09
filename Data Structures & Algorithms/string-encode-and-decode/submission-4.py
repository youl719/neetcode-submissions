class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for s in strs:
            res.append(str(len(s)) + '#'+ s )
        return "".join(res)
    def decode(self, s: str) -> List[str]:
        r = 0 
        res = []
        while r< len(s) -1 :
            l = r
            while s[r] != "#":
                r+=1 
            num = int(s[l:r])
            res.append(s[r+1:r+1+num])
            r = r+1 + num

        return res
            