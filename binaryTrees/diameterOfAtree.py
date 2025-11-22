from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.diameter = 0  # Initialize the diameter

        def maxHeight(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            
            left_height = maxHeight(node.left)  # Height of left subtree
            right_height = maxHeight(node.right)  # Height of right subtree
            
            # Update the diameter at this node
            self.diameter = max(self.diameter, left_height + right_height)
            
            # Return the height of the current node
            return max(left_height, right_height) + 1

        maxHeight(root) 
        return self.diameter  
    


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def dfs(root):
            nonlocal res

            if not root:
                return 0
            left = dfs(root.left)
            right = dfs(root.right)
            res = max(res, left + right)

            return 1 + max(left, right)

        dfs(root)
        return res