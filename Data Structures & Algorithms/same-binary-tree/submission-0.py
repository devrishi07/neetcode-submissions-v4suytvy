class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:


        def recurse(p, q):
            if not p and not q:
                return True
            
            if (not p or not q) or (p.val != q.val):
                return False
            
            return recurse(p.left, q.left) and recurse(p.right, q.right)
        
        res = recurse(p, q)
        return res
            



        