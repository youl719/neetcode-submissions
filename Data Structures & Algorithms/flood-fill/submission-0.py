class Solution:
    
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        og_colour = image[sr][sc]
        visited = set() 

        def dfs(image,row,col,color):
            if (min(row,col) >=0 and 
                row < len(image) and
                col < len(image[0]) and
                (row,col) not in visited and 
                image[row][col] == og_colour):

                image[row][col] = color
                visited.add((row,col))
                dfs(image,row+1,col,color)
                dfs(image,row-1,col,color)
                dfs(image,row,col+1,color)
                dfs(image,row,col-1,color)
        
        dfs(image,sr,sc,color)
        return image

