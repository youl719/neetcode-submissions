class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def euclidean_dist(point:List[int]):
            return (math.sqrt(point[0]**2+point[1]**2))

        res = []
        minHeap = []
        for point in points:
            minHeap.append([euclidean_dist(point),point])
        heapq.heapify(minHeap)

        for i in range(0,k):
            res.append(heapq.heappop(minHeap)[1])
        
        return res 