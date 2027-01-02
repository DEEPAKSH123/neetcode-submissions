class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        if n==1:
            return 1
        map=defaultdict(list)
        trusted=set()
        for a,b in trust:
            map[b].append(a)
            trusted.add(a)
        
        for element in map:
            if len(map[element])==n-1 and element not in trusted:
                return element
        
        return -1
        