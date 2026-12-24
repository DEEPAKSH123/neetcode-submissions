class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pivot=0
        def reverse(l,r):
            while l<r:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
                r-=1
        
        for i in range(len(nums)-2,-1,-1):
            if nums[i] < nums[i+1]:
                pivot=i
                break
            
        for i in range(len(nums)-1,pivot-1,-1):
            
            if nums[i]>nums[pivot]:
                nums[i],nums[pivot]=nums[pivot],nums[i]
                break
        if pivot==0:
            pivot=-1
        reverse(pivot+1,len(nums)-1)