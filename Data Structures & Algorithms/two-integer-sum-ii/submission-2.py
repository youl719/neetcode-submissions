class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        
        for i in range(len(numbers)):
            diff = target - numbers[i]
            res_idx = self.Binary_search(numbers, i + 1, len(numbers) - 1, diff)
            if res_idx != None:
                return [i+1,res_idx+1]
            

    def Binary_search(self, array,left, right,target):
        l, r = left, right         
        while l<=r:
            m = (l+r)//2
            if array[m] == target:
                return m
            elif array[m]<target:
                l = m+1 
            else:
                r = m -1 
        return None
            

