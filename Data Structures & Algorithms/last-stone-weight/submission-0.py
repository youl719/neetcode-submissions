class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        neg_stones = [-x for x in stones]
        heapq.heapify(neg_stones)
        stone_heap = neg_stones
        while len(stone_heap)>=2:
            stone_1 = heapq.heappop(stone_heap)
            stone_2 = heapq.heappop(stone_heap)
            if stone_1 == stone_2:
                continue
            else:
                heapq.heappush(stone_heap, stone_1 - stone_2)
        
        return (0 if len(stone_heap)==0 else -stone_heap[0])