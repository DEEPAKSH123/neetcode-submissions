from functools import cache
class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        @cache
        def dfs(i,canBuy):
            if i==len(nums):
                return 0
            
            skip=dfs(i+1,canBuy)
            include=0
            if canBuy:
                include=-nums[i]+dfs(i+1,False)
            else:
                include=nums[i] + dfs(i+1,True)
            return max(skip,include)
        return dfs(0,True)

        