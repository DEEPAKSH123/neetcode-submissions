class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:


        cache=[[0] * (amount+1) for i in range(len(coins)+1)]

        for c in range(amount):
            cache[-1][c]=amount+1
        
        for i in range(len(coins)-1,-1,-1):
            for j in range(amount,-1,-1):
                skip=cache[i+1][j]
                include=amount+1
                if (j+coins[i])<=amount:
                    include=1 + cache[i][(j+coins[i])]
                cache[i][j]=min(skip,include)
        
        return cache[0][0] if cache[0][0]!=amount+1 else -1
        