class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        nei=[(0,1),(1,0),(0,-1),(-1,0)]
        row,col=len(grid),len(grid[0])
        q=deque()
        fresh=0
        for r in range(row):
            for c in range(col):
                if grid[r][c]==2:
                    q.append((r,c))
                elif grid[r][c]==1:
                    fresh+=1
        
        time=0
        print(q,fresh)
        while q and fresh:
            time+=1
            
            for i in range(len(q)):
                r,c=q.popleft()

                for dr,dc in nei:
                    if r+dr<0 or r+dr==row or c+dc<0 or c+dc==col or grid[r+dr][c+dc]!=1:
                        continue
                    print("cant come")
                    fresh-=1
                    grid[r+dr][c+dc]=2
                    q.append((r+dr,c+dc)) 
                    if fresh==0:
                        return time
                    
            
            
        
        return time if fresh==0 else -1
        