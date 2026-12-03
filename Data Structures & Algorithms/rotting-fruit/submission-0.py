class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = collections.deque()
        fresh_fruits = set()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i,j))
                if grid[i][j] == 1:
                    fresh_fruits.add((i,j))
        
        if not fresh_fruits:
            return 0

        time_taken = 0
        while q:
            qLen = len(q)
            for n in range(qLen):
                row, col = q.popleft()

                directions = ((1,0),(0,1),(-1,0),(0,-1))
                for rd, cd in directions:
                    nr, nc = row+rd, col+cd
                    if (nr >= 0 and nc >= 0 and 
                        nr < len(grid) and
                        nc < len(grid[0]) and
                        (nr, nc) in fresh_fruits):

                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh_fruits.remove((nr, nc))
                        if not fresh_fruits:
                            return time_taken + 1
            time_taken += 1 
        
        return -1