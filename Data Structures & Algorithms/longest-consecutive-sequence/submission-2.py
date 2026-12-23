class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res=1
        nums=set(nums)
        for n in nums :
            if (n-1) not in nums:
                length=1
                while (n+length) in nums:
                    length+=1
                    res=max(res,length)
        return res if nums else 0