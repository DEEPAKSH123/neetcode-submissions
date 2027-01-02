class Solution:
    def solve(self, board: List[List[str]]) -> None:
        row,col=len(board),len(board[0])

        def dfs(r,c,ch):

            if r<0 or c<0 or r==row or c==col or board[r][c]!="O":
                return

            board[r][c]=ch
            dfs(r+1,c,ch)
            dfs(r-1,c,ch)
            dfs(r,c+1,ch)
            dfs(r,c-1,ch)

            
        for r in range(row):
            for c in range(col):
                if board[r][c]=="O" and (r == 0 or r==row-1 or c==0 or c==col-1):
                    dfs(r,c,"T")
                
                
        for r in range(row):
            for c in range(col):
                if board[r][c]=="O":
                    dfs(r,c,"M")
        
        for r in range(row):
            for c in range(col):
                if board[r][c]=="M":
                    board[r][c]="X"
                elif board[r][c]=="T":
                    board[r][c]="O"
        

        
        



        