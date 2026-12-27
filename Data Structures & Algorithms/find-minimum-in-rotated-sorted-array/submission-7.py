class Solution:
    def findMin(self, nums: List[int]) -> int:
        l=0
        r=len(nums)-1
        while l<=r:
            m=(l+r)//2

            if nums[l]<=nums[r]:
                return nums[l]
            
            if (nums[m]<nums[m+1] or m==len(nums)-1) and (nums[m]<nums[m-1] or m==0):
                return nums[m]
            elif nums[m]>=nums[l]:
                l=m+1
            else:
                r=m-1
        return -1
        