class Solution:
    def climbStairs(self, n: int) -> int:
        first=0
        sec=1
    

        for i in range(n-1,-1,-1):
            temp=first+sec
            first=sec
            sec=temp
        return sec
        