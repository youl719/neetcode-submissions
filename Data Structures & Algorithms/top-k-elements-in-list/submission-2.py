class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        counts = defaultdict(int)
        for n in nums:
            counts[n]+=1

        sorted_items = sorted(list(counts.items()),key=lambda x:x[1],reverse = True)

        sol = []
        for i in range(k):
            sol.append(sorted_items[i][0])
        
        return sol