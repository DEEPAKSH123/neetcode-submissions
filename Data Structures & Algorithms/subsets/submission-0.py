class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        res=[]
        def dfs(i):
            if i==len(nums):
                ans.append(res.copy())
                return
            dfs(i+1)
            res.append(nums[i])
            dfs(i+1)
            res.pop()
        dfs(0)
        return ans
        
        