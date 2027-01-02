class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res=[]
        map=defaultdict(list)
        for i in range(numCourses):
            map[i]=[]
        for a,b in prerequisites:
            map[a].append(b)

        visited=set()
        
        def dfs(i,visit):
            if i in visit:
                return False
            
            if i in visited:
                return True
            
            
            visit.add(i)
            
            
            
            for n in map[i]:
                if not dfs(n,visit):
                    return False
                
                
            visited.add(i)
            res.append(i)
            visit.remove(i)
            
            map[i]=[]
            return True
        

        for i in range(numCourses):
            if not dfs(i,set()):
                return []
        
        return res