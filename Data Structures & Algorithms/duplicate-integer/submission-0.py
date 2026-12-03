class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numhash = {}
        for i in nums:
            if i in numhash:
                return True
            numhash[i] = 1
        return False