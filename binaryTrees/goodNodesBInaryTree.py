from binaryTrees.treenode import TreeNode
from collections import deque

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(node,maxVal): 
            if not node: 
                return 0 
            

            res = 1 if node.val >= maxVal else 0 
            maxVal = max(maxVal, node.val)
            res += dfs(node.left , maxVal)
            res += dfs(node.right , maxVal)

        return dfs(root,root.val)
    

class Solution: 
    def goodNodes(self, root: TreeNode) -> int:
        res =  0 

        q = deque() 

        q.append((root, -float('inf')))

        while q: 
            node , maxVal = q.popleft()

            if node.val >= maxVal: 
                res += 1 
            
            if node.left: 
                q.append((node , max(maxVal,node)))
            
            if node.right: 
                q.append((node, max(maxVal , node.val)))

        
        return res 