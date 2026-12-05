class Solution:
    def trap(self, height: List[int]) -> int:
        Stack = []
        pointer  = 0
        total_vol = 0
        while pointer < len(height):
                while Stack and height[Stack[-1]]<=height[pointer]:
                    index = Stack.pop()
                    if not Stack:
                        break
                    left_wall = Stack[-1]     
                    total_vol += (min(height[left_wall], height[pointer]) - height[index])*(pointer - left_wall - 1)
                Stack.append(pointer)
            
                pointer +=1 

        return total_vol
