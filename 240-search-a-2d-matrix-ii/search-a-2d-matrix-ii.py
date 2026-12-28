class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m=0
        n=len(matrix[0])-1
        while n>=0 and  m<len(matrix):
            if matrix[m][n]==target:
                return True
            elif target<matrix[m][n]:
                n-=1
            else:
                m+=1
        return False


