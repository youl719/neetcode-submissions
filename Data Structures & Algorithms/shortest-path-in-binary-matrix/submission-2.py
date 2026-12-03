class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0] == 1:
            return -1
        visited = set()
        self.res = 0   
        def bfs(r,c):
            dim = len(grid)   
            q= collections.deque()
            q.append((r,c))
            visited.add((r,c))
            while q: 
                qLen = len(q)
                self.res += 1 
                for i in range(qLen):
                    row,col = q.popleft()
                    if (row,col) == (dim-1,dim-1):
                        return self.res

                    directions = ((1,0),(1,1),(1,-1),(0,1),(0,-1),
                                    (-1,0),(-1,1),(-1,-1))
                    for rd,cd in directions:
                        nr, nc = row + rd, col + cd
                        if (0 <= nr < dim and 0 <= nc < dim and 
                            grid[nr][nc] == 0 and (nr, nc) not in visited):
                            q.append((nr,nc))
                            visited.add((nr,nc))
            return -1 
        
        return bfs(0,0)