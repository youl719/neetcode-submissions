class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        bracket_map= {")":"(","]":"[","}":"{"}
        for char in s: 
            if char in bracket_map:
                if stack and bracket_map[char] == stack[-1]:
                    stack.pop()

                else: 
                    return False
            else:
                stack.append(char)
        if not stack:
            return True
        else:
            return False
            

