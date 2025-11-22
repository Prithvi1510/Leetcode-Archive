from binaryTrees.treenode import TreeNode
from typing import Optional
from collections import deque



###DFS Method 
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        if root is None: 
            return True

        def dfs(root,lowVal,highVal): 

            if root is None:  
                return True 
            

            if not(lowVal < root.Val < highVal): 
                return False 
            
            leftSubtree = dfs(root.left , lowVal , root.val)
            rightSubtree = dfs(root.right , root.val , highVal )

            return leftSubtree and rightSubtree 
 

        return dfs(root, -float('inf'), float('inf')) 
    

class Solution(): 

    def isvalidBST(self , root): 

        if root is None: 
            return True
        
        q = deque() 

        q.append([(root,-float('inf') , float('inf'))])

        while q: 

            node , left , right = q.popleft()
            
            if not (left < node.val < right): 
                return False
            
            if node.left: 
                q.append(node.left , left , node.val)

            if node.right: 
                q.append(node.right , node.val, right) 


        return True            

###Brute Force This doesnt make sense thb dont check it 
class Solution:
    left_check = staticmethod(lambda val, limit: val < limit)
    right_check = staticmethod(lambda val, limit: val > limit)

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        if (not self.isValid(root.left, root.val, self.left_check) or
            not self.isValid(root.right, root.val, self.right_check)):
            return False

        return self.isValidBST(root.left) and self.isValidBST(root.right)

    def isValid(self, root: Optional[TreeNode], limit: int, check) -> bool:
        if not root:
            return True
        if not check(root.val, limit):
            return False
        return (self.isValid(root.left, limit, check) and
                self.isValid(root.right, limit, check))