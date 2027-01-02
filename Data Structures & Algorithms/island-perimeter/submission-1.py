class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        row,col=len(grid),len(grid[0])
        def checkEdges(r,c):
            res=0
            res += 1 if (r==row-1 or grid[r+1][c]==0) else 0   
            res += 1 if (r==0 or grid[r-1][c]==0)  else 0
            res += 1 if (c==col-1 or grid[r][c+1]==0)  else 0
            res += 1 if (c==0 or grid[r][c-1]==0 ) else 0

            return res

        visit=set()

        def dfs(r,c):

            if r<0 or c<0 or r==row or c==col:
                return 0

            if (r,c) in visit:
                return 0

            if grid[r][c]!=1:
                return 0

            visit.add((r,c))
            
            return checkEdges(r,c) + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)    
            
            
               
        blocks=0
        for r in range(row):
            for c in range(col):
                if grid[r][c]==1:
                    blocks+=dfs(r,c)
                    return blocks
        