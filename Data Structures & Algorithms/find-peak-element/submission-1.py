class Solution:
    def findPeakElement(self, nums: List[int]) -> int:

        l=0
        n=len(nums)
        r=n-1
        while l<=r:
            m=(l+r)//2

            if (m==n-1 or nums[m]>nums[m+1]) and (m==0 or nums[m]>nums[m-1]):
                return m
            elif (m==0 and nums[m]<nums[m+1]) or (m>0 and nums[m]>=nums[m-1]):
                l=m+1
            else:
                r=m-1
        return -1     