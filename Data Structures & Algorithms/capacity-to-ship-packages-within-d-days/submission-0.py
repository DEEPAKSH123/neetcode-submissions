class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def Valid(maxWeight):

            curWt=0
            day=1
            for w in weights:
                curWt+=w
                if curWt>maxWeight:
                    day+=1
                    curWt=w
                    if day>days:
                        return False
            return True

        
        s=max(weights)
        e=sum(weights)
        res=-1
        while s<=e:
            m=(s+e)//2

            if Valid(m):
                res=m
                e=m-1
            else:
                s=m+1
        return res
            
