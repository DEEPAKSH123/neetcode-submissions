class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        map=defaultdict(list)
        for i in range(numCourses):
            map[i]=[]
        for a,b in prerequisites:
            map[a].append(b)

        
        
        def dfs(i,visit):
            if i in visit:
                return False
            
            
            visit.add(i)

            
            
            for n in map[i]:
                if not dfs(n,visit):
                    return False
            visit.remove(i)
            map[i]=[]
            return True
        

        for i in range(numCourses):
            if not dfs(i,set()):
                return False
        return True
        