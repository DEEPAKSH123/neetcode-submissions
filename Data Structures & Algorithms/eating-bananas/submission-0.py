class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        s=1
        res=-1
        e=max(piles)
        while s<=e:
            m=(s+e)//2
            timeTaken=0  
            for p in piles:
                timeTaken+=math.ceil(p/m)
            if timeTaken<=h:
                res=m
                e=m-1
            else:
                s=m+1
        return res