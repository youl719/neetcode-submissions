class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        Stack = []
        answer = [0]*len(temperatures)
        for i,t in enumerate(temperatures):
            while Stack and Stack[-1][0]<t:
                stackT,stacki =Stack.pop()
                answer[stacki] = i-stacki

            Stack.append([t,i])
        return answer

