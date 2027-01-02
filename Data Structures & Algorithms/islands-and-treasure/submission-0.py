class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        nei=[(0,1),(1,0),(0,-1),(-1,0)]
        row,col=len(grid),len(grid[0])
        q=deque()
        for r in range(row):
            for c in range(col):
                if grid[r][c]==0:
                    q.append((r,c))
        
        dist=1
        while q:
            
            for i in range(len(q)):
                r,c=q.popleft()

                for dr,dc in nei:
                    if r+dr<0 or r+dr==row or c+dc<0 or c+dc==col or grid[r+dr][c+dc]!=2147483647:
                        continue
                    grid[r+dr][c+dc]=dist
                    q.append((r+dr,c+dc)) 
            dist+=1
        
        