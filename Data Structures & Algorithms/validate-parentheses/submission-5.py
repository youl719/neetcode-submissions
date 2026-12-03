class Solution:
    def isValid(self, s: str) -> bool:
        map = {"}":"{","]":"[",")":"("}
        Stack = []
        for c in s:
            if Stack and c in map:
                if map[c]==Stack[-1]:
                    Stack.pop()
                else:
                    return False
            
            else:
                Stack.append(c)
                
        if not Stack:
            return True
        else:
            return False



        