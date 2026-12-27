class Solution:
    def largestRectangleArea(self, nums: List[int]) -> int:
        r1, r2, res = [], [], 0
        stack = []
        
        for i in range(len(nums)):
            while stack and nums[i] <= nums[stack[-1]]:
                stack.pop()
            
            if stack:
                r1.append(stack[-1])
            else:
                r1.append(-1)          # Changed from i to -1
            stack.append(i)

        stack = []
        for i in range(len(nums) - 1, -1, -1):
            while stack and nums[i] <= nums[stack[-1]]:
                stack.pop()
            
            if stack:
                r2.append(stack[-1])
            else:
                r2.append(len(nums))   # Changed from i to len(nums)
            stack.append(i)
        
        r2.reverse()

        for i in range(len(nums)):
            curMax = nums[i] * (r2[i] - r1[i] - 1)   # Changed from abs(r1[i] - r2[i]) + 1
            res = max(res, curMax)
            
        return res
