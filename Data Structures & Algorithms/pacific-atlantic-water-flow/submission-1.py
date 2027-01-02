class Solution:
    def pacificAtlantic(self, grid: List[List[int]]) -> List[List[int]]:
        pacific=set()
        atlantic=set()
        row,col=len(grid),len(grid[0])

        def dfs(r,c,visit,prev):

            if r<0 or c<0 or r==row or c==col or (r,c) in visit or grid[r][c] < prev:
                return
            val=grid[r][c]
            visit.add((r,c))
            dfs(r+1,c,visit,val)
            dfs(r-1,c,visit,val)
            dfs(r,c+1,visit,val)
            dfs(r,c-1,visit,val)

        for r in range(row):
            dfs(r,0,pacific,grid[r][0])
            dfs(r,col-1,atlantic,grid[r][col-1])
        
        for c in range(col):
            dfs(0,c,pacific,grid[0][c])
            dfs(row-1,c,atlantic,grid[row-1][c])
        res=[]
        for p in pacific:
            if p in atlantic:
                a,b=p
                res.append([a,b])
        return res
        
        
        