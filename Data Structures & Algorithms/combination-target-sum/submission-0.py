class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        ans=[]
        res=[]
        def dfs(i,curSum):
            if curSum>target:
                return
            if i==len(nums):
                if curSum==target:
                    ans.append(res.copy())
                return
            dfs(i+1,curSum)
            res.append(nums[i])
            dfs(i,curSum+nums[i])
            res.pop()
        dfs(0,0)
        return ans