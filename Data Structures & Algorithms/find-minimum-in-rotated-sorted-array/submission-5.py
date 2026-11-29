class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        l=0
        r=len(nums)-1
        n=len(nums)
        
        while l<=r:
            if nums[l]<nums[r]:
                return nums[l]
            m=(l+r)//2
            prev=(m-1) if m>0 else n-1
            next=(m+1) if m!=n-1 else 0
            if nums[m]<=nums[prev] and nums[m]<=nums[next]:
                return nums[m]
            elif nums[m]>=nums[l]:
                l=m+1
            elif nums[m]<=nums[r]:
                r=m-1
        return -1