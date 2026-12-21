class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        

        def helper(p, q):
            if not p and not q:
                return True
            
            if not p or not q:
                return False
            
            if p.val != q.val:
                return False
            
            return helper(p.left, q.right) and helper(p.right, q.left)
        
        return helper(root.left, root.right)