class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        visit=set()
        row=len(grid)
        col=len(grid[0])
        def dfs(i,j):
            if i<0 or j<0 or i==row or j==col or(i,j) in visit or grid[i][j]==0:
                return 0
            
            visit.add((i,j))
            return 1 + dfs(i+1,j) + dfs(i-1,j) + dfs(i,j+1) + dfs(i,j-1)
            
        res=0
        a=0
        for r in range(row):
            for c in range(col):
                if (r,c) not in visit and grid[r][c]==1:
                    a=dfs(r,c)
                res=max(res,a)
        return res