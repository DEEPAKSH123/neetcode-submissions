class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        first,sec=0,0

        for i in range(len(cost)-1,-1,-1):
            one=first+cost[i]
            two=sec+cost[i]
            temp=min(one,two)
            sec=first
            first=temp
        return min(first,sec)
        