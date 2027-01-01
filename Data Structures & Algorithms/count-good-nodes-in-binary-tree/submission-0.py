# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        if not root:
            return 0
        
        def dfs(node,prev):

            if not node:
                return 0
            
            res=1 if node.val>=prev else 0
            val=max(node.val,prev)
            return res+dfs(node.left,val)+dfs(node.right,val)
        return dfs(root,root.val)
        