class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        bucket = [[] for i in range(0,len(nums)+1)]
        result =[]
        for n in nums:
            count[n]= count.get(n,0)+1
        
        for n, j in count.items():
            bucket[j].append(n)
        
        for i in range (len(nums),0,-1):
            for char in bucket[i]:
                result.append(char)
                if len(result) == k:
                    return result
                
