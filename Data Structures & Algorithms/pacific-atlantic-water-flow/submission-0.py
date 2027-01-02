class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        row,col=len(heights),len(heights[0])
        pacific=set()
        atlantic=set()

        



        def dfs(i,j,isPacific,prev,visit):

            if i<0 or j<0 or i==row or j==col or heights[i][j]>prev or (i,j) in visit:
                return False

            if isPacific:
                if i==0 or j==0 or (i,j) in pacific:
                    return True
            else:
                if i==row-1 or j==col-1 or (i,j) in atlantic:
                    return True
            

            visit.add((i,j))
            val=heights[i][j]
            return dfs(i+1,j,isPacific,val,visit) or dfs(i-1,j,isPacific,val,visit) or dfs(i,j+1,isPacific,val,visit) or dfs(i,j-1,isPacific,val,visit)
        

        for r in range(row):
            for c in range(col):
                if dfs(r,c,True,heights[r][c],set()):
                    pacific.add((r,c))
                
                if dfs(r,c,False,heights[r][c],set()):
                    atlantic.add((r,c))

            

        res=[]
        for p in pacific:
            if p in atlantic:
                a,b=p
                res.append([a,b])
            
        
        return res
        