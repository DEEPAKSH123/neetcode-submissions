class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans=[]
        res=[]
        def dfs(open,close):

            
            if n==open==close:
                ans.append("".join(res))
                return
            if open<n:
                res.append("(")
                dfs(open+1,close)
                res.pop()
            if open>close:
                res.append(")")
                dfs(open,close+1)
                res.pop()
        
        dfs(0,0)
        return ans

            
        