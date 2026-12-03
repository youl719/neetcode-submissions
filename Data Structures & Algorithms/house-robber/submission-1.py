class Solution:
    def rob(self, nums: List[int]) -> int:
        list_len = len(nums)
        cache = {}

        def dfs(i):
            if i >= list_len:
                return 0
            
            if i == list_len - 1:
                return nums[i]
            
            if i in cache:
                return cache[i]
            
            cache[i] = max(nums[i]+dfs(i+2),dfs(i+1))

            return cache[i]

        return dfs(0)