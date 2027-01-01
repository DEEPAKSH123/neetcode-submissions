class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        row,col=len(board),len(board[0])

        def dfs(r,c,i,visit):
            if i==len(word):
                return True
            if r<0 or c<0 or r==row or c==col:
                return False
            if (r,c) in visit:
                return False
            if board[r][c]!=word[i]:
                return False
            
            visit.add((r,c))
            
            ans = dfs(r+1,c,i+1,visit) or dfs(r,c+1,i+1,visit) or dfs(r,c-1,i+1,visit) or dfs(r-1,c,i+1,visit)      

            visit.remove((r,c))

            return ans
        
        for i in range(row):
            for j in range(col):
                if dfs(i,j,0,set()):
                    return True
        return False
        
        