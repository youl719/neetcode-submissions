class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = 1 
        prefix_list =[]  
        for i in range(0,len(nums)):
            prefix_list.append(prefix)
            prefix*=nums[i]

        suffix = 1 
        suffix_list =[]

        for j in range(len(nums)-1,-1,-1):
            suffix_list.append(suffix)
            suffix *= nums[j]
        
        suffix_list.reverse()
        sol = []
        for i in range(len(nums)):
            sol.append(prefix_list[i]*suffix_list[i])
        
        return sol