# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:  
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if not p and not q:
                return True
            if (not p and q) or (not q and p):
                return False
            
            if p.val!=q.val:
                return False
            
            return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)



    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        if not root and not subRoot:
            return True
        if not root and subRoot:
            return False
        if not subRoot and root:
            return True
        if root.val==subRoot.val:
            return self.isSameTree(root,subRoot) or self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
        else:
            return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)

    