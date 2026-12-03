import collections

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visit = set()
        islands = 0

        def bfs(start_r, start_c):
            q = collections.deque()
            visit.add((start_r, start_c))
            q.append((start_r, start_c))
            
            while q:
                row, col = q.popleft()
                directions = [[1, 0], [0, 1], [-1, 0], [0, -1]]
                
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    # Check bounds, if it's land, and if not visited
                    if (0 <= nr < rows and 
                        0 <= nc < cols and 
                        grid[nr][nc] == "1" and 
                        (nr, nc) not in visit):
                        
                        q.append((nr, nc))
                        visit.add((nr, nc)) # Mark visited immediately when adding to queue
            

        for r in range(rows):
            for c in range(cols):
                # Only start a BFS if we find unvisited land
                if grid[r][c] == "1" and (r, c) not in visit:
                    bfs(r, c)
                    islands += 1 
        
        return islands

        