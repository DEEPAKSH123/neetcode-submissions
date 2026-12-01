class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res=nums[0]
        curMin,curMax=1,1
        for n in nums:
            temp=curMax
            curMax=max(n,n*curMax,n*curMin)
            curMin=min(n,n*temp,n*curMin)
            res=max(res,curMax)
            
            
        return res
        