class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix = 1,1 
        pre_list  =[]
        suf_list = []
        for i in range(len(nums)):
            pre_list.append(prefix)
            suf_list.append(suffix)
            prefix *= nums[i]
            suffix *= nums[-(i+1)]
        
        suf_list= suf_list[::-1]

        res = []
        for i in range(len(pre_list)):
            res.append(pre_list[i]*suf_list[i])
    
        return res
