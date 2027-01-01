class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res=[]
        cur=[]
        def dfs(i):

            if i==len(nums):
                res.append(cur.copy())
                return
            j=i
            while j+1<len(nums) and nums[j]==nums[j+1]:
                j+=1
            dfs(j+1)

            cur.append(nums[i])
            dfs(i+1)
            cur.pop()
        
        dfs(0)
        return res