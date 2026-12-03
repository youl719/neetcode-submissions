class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums)-1 
        while l<r:
            m = (l+r)//2
            if nums[m]>nums[r]:
                l = m+1 
            
            else: 
                r = m
            
        pivot = l
        return max(self.binary_search(nums,target,0,pivot),self.binary_search(nums,target,pivot,len(nums)-1))    
    
    def binary_search(self,nums,target,left,right):
        m = (left+right)//2
        if nums[m] == target:
            return m
        if left>= right:
            return -1 
        
        elif nums[m]<target:
            return self.binary_search(nums,target,m+1,right)
        else:
            return self.binary_search(nums,target,left,m-1)
