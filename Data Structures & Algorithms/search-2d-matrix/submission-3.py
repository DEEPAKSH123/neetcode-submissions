class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        row=len(matrix)-1
        col=len(matrix[0])-1
        r=0
        c=0
        while r<=row:
            midRow=(r+row)//2
            if target<matrix[midRow][0]:
                row=midRow-1
            elif target>matrix[midRow][-1]:
                r=midRow+1
            else:
                s=0
                e=col
                while s<=e:
                    m=(s+e)//2
                    if matrix[midRow][m]==target:
                        return True
                    elif matrix[midRow][m]>target:
                        e=m-1
                    else:
                        s=m+1
                return False
        return False                       

        