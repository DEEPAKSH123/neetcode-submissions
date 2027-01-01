class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res=[]
        cur=[]
        
        def dfs(i):
            if sum(cur)>target:
                return
            if i==len(candidates):
                if sum(cur)==target:
                    res.append(cur.copy())
                return


            cur.append(candidates[i])
            dfs(i+1)
            cur.pop()
            while i+1<len(candidates) and candidates[i]==candidates[i+1]:
                i+=1
            dfs(i+1)
        dfs(0)
        return res

        