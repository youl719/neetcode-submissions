class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        counts = defaultdict(int)
        for number in nums:
            counts[number]+=1
        
        n = len(nums)
        buckets = [[] for _ in range(n+1)]
        for c in counts:
            buckets[counts[c]].append(c)
        
        flattened = [num for bucket in buckets for num in bucket] 
        sol = []
        for i in range(k):
            sol.append(flattened[-(i+1)])
            print(sol)
        return sol
        