class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROW = len(matrix)-1
        COL = len(matrix[0]) -1 
        u, d = 0, ROW
        while u<=d:
            m = (u+d)//2 

            if matrix[m][0]<=target<=matrix[m][COL]:
                l, r = 0, COL
                while l<=r:
                    n = (l+r)//2
                    if matrix[m][n] == target:
                        return True
                    elif matrix[m][n]< target:
                        l = n +1
                    
                    else:
                        r = n -1 

                return False


            
            elif target<matrix[m][0]:
                d = m-1
            
            else:
                u = m+1 



        return False