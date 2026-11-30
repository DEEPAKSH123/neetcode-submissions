class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        res=[]
        nums.sort()
        def dfs(i,curSum):
            if i==len(nums):
                ans.append(res.copy())
                return
            res.append(nums[i])
            dfs(i+1,curSum+nums[i])
            res.pop()
            while i+1<len(nums) and nums[i]==nums[i+1] :
                i+=1
            dfs(i+1,curSum)
        dfs(0,0)
        return ans