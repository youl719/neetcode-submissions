class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        close_to_open_hashmap = {")":"(","]":"[","}":"{"}
        for i in s:
            if i in close_to_open_hashmap:
                if stack and stack[-1]== close_to_open_hashmap[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        if not stack:
            return True
        else:
            return False