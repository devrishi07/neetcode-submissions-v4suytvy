from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]: 
        if not root: return []
        queue = [root]
        res = []

        while queue:
            level = []

            for i in range(len(queue)):
                node = queue.pop(0)
                
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
                level.append(node.val)
            res.append(level)
        
        return res


        
        

        