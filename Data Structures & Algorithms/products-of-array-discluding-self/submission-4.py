class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total_product = 1
        for num in nums:
            total_product *= num
        
        zero_count = 0 
        for num in nums:
            if num ==0:
                zero_count +=1

        sol =[]
        if zero_count ==0: 
            for num in nums:
                sol.append(int(total_product/num))
        elif zero_count ==1:
            nonzero_prod =1 
            for i in range(len(nums)):
                if nums[i] !=0:
                    nonzero_prod *= nums[i]
                else:
                    zero_index =i 
                sol.append(0)
            sol[zero_index]= nonzero_prod
        
        else: 
            for i in range(len(nums)):
                sol.append(0)
        return sol