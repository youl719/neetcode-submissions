class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""
        for s in strs:
            string = string +  str(len(s))+ "#" +s 
        print(string)
        return string
    
        return string
    def decode(self, s: str) -> List[str]:
        r = 0 
        sol = []
        while r < len(s)-1:
            l = r
            while s[r] !="#":
                r+=1 
            num = int(s[l:r])
            sol.append(s[r+1:r+1+num])
            r = r+1+num 
        return sol 
