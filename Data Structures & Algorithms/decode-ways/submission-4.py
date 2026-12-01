from functools import cache
class Solution:
    def numDecodings(self, s: str) -> int:


        @cache
        def dfs(i):
            if i==len(s):
                return 1
            t1,t2=0,0
            if s[i]=="0":
                return 0
            t1=dfs(i+1)
            num=int(s[i:i+2])
            if 1<=num<=26 and i+2<=len(s):
                t2=dfs(i+2)
            
            return t1+t2
        return dfs(0)
        