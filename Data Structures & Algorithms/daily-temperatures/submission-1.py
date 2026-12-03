class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        Stack = []
        res = [0] * len(temperatures)
        for i, t in enumerate(temperatures):
            while Stack and Stack[-1][0] < t:
                StackT, StackI = Stack.pop()
                res[StackI] = i - StackI
            Stack.append([t,i])
            
            
        return res
