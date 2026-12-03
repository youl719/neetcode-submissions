class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        def bfs(r,c):
            if grid[0][0] == 1:
                return -1 
            q= collections.deque()
            q.append((0,0))
            grid[0][0] = 1
            ROW  = len(grid)
            COL = len(grid[0])
            res = 0 
            while q:
                length = len(q)
                res += 1
                for i in range(length):
                    cur_row,cur_col = q.popleft()
                    if cur_row == ROW - 1 and cur_col == COL - 1:
                        return res
                    directions = ((0,1),(1,0),(1,1),(-1,0),(0,-1),(-1,-1),(-1,1),(1,-1))
                    for rd, cd in directions:
                        nr, nc = cur_row + rd, cur_col + cd
                        if (0 <= nr < ROW and
                            0 <= nc < COL and 
                            grid[nr][nc] == 0):
                            grid[nr][nc] = 1
                            q.append((nr, nc))
            
            return -1 

        return bfs(0,0)