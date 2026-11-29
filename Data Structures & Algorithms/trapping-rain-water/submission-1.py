class Solution:
    def trap(self, height: List[int]) -> int:


        left,right=height[0],height[-1]
        res=0
        l,r=0,len(height)-1
        while l<r:
            if left<right:
                res+=(left-height[l]) if (left-height[l]) > 0 else 0
                l+=1
                left=max(left,height[l])
            else:
                res+=(right-height[r]) if (right - height[r]) > 0 else 0
                r-=1
                right=max(right,height[r])
        return res
