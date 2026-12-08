class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        freq_counter = defaultdict(int)
        for num in nums:
            freq_counter[num] +=1 
    
        n = len(nums)
        buckets = [[] for _ in range(n+1)]

        for key, value in freq_counter.items():
            buckets[value].append(key)

        final_list = []
        for element in buckets:
            for b in element:
                final_list.append(b)

        return final_list[-k:]
        
