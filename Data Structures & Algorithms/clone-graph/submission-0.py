"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        oldToNew={}
        if not node:
            return None
        def dfs(node):
            if node in oldToNew:
                return 
            
            oldToNew[node]=Node(node.val)
            for n in node.neighbors:
                dfs(n)
        dfs(node)

        for element in oldToNew:
            nList=element.neighbors
            req=[]
            for i in nList:
                req.append(oldToNew[i])
            oldToNew[element].neighbors=req
        
        return oldToNew[node]
        