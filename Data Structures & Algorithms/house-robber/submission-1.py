class Solution:
    def rob(self, nums: List[int]) -> int:

        first,sec=0,0

        for i in range(len(nums)-1,-1,-1):

            rob=nums[i]+sec
            skip=first
            temp=max(rob,skip)
            sec=first
            first=temp
        
        return first
        