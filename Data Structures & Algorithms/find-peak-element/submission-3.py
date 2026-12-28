class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        l=0
        h=len(nums)-1
        while l<=h:
            m=(l+h)//2
            if (m == len(nums) - 1 or nums[m] > nums[m + 1]) and (m == 0 or nums[m] > nums[m - 1]):
                return m
            elif m+1<len(nums) and nums[m]<nums[m+1]:
                l=m+1
            else:
                h=m-1
        return -1
        