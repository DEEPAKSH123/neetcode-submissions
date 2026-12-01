class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums)==1:
            return nums[0]


        def rob1(nums: List[int]) -> int:

            first,sec=0,0

            for i in range(len(nums)-1,-1,-1):

                rob=nums[i]+sec
                skip=first
                temp=max(rob,skip)
                sec=first
                first=temp
            
            return first


        return max(rob1(nums[1:]),rob1(nums[:-1]))
        