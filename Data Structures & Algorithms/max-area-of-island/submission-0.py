class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visited = set()
        self.res = 0 
        def dfs(row, col):
            if (row < 0 or col < 0 or 
                row >= len(grid) or
                col >= len(grid[0]) or
                grid[row][col] == 0 or
                (row,col) in visited):
                    return 0
            
            visited.add((row,col))
            count = 1
            directions = ((1,0),(-1,0),(0,1),(0,-1))
            for rd, cd in directions:
                count += dfs(row+rd, col+cd)
            return count
            
        for i in range(len(grid)):
             for j in range(len(grid[0])):
                if grid[i][j] == 1 and (i, j) not in visited:
                    self.res = max(self.res, dfs(i, j))
        
        return self.res