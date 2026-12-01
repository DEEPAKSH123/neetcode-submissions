class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visit=set()
        row=len(grid)
        col=len(grid[0])
        def dfs(i,j):
            if i<0 or j<0 or i==row or j==col or(i,j) in visit or grid[i][j]=="0":
                return
            
            visit.add((i,j))
            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)
        res=0
        for r in range(row):
            for c in range(col):
                if (r,c) not in visit and grid[r][c]=="1":
                    dfs(r,c)
                    res+=1
        return res
        