class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        map={
            1:[],
            2:["a","b","c"],
            3:["d","e","f"],
            4:["g","h","i"],
            5:["j","k","l"],
            6:["m","n","o"],
            7:["p","r","s","q"],
            8:["t","u","v"],
            9:["w","y","x","z"],
            0:[]
        }
        res=[]
        if len(digits)==0:
            return []
        def dfs(i,str):
            if i==len(digits):
                res.append(str)
                return

            for c in map[int(digits[i])]:
                dfs(i+1,str+c)
        dfs(0,"")
        return res
