class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def reverse(start,nums):
            end=len(nums)-1
            while start<end:
                nums[start],nums[end]=nums[end],nums[start]
                start+=1
                end-=1
        r=len(nums)-1
        while r>=1 and nums[r]<=nums[r-1]:
            r-=1
        pivot=r-1
        if pivot>=0:

            j=len(nums)-1
            while nums[j]<=nums[pivot]:
                j-=1
            
            nums[j],nums[pivot]=nums[pivot],nums[j]
        
        reverse(r,nums)
        