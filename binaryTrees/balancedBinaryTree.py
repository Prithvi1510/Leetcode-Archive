from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
   
    def isBalanced(self, root: Optional[TreeNode]) -> bool: 
        if root is None: 
            return True
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        if(abs(right - left)  > 1):
            return False

        return True


    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        # Recursively compute the depth of each subtree and return the maximum
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return max(left_depth, right_depth) + 1



# Test case 1: Balanced binary tree
#        1
#       / \
#      2   3
#     / \
#    4   5
root1 = TreeNode(1)
root1.left = TreeNode(2)
root1.right = TreeNode(3)
root1.left.left = TreeNode(4)
root1.left.right = TreeNode(5)

# Test case 2: Unbalanced binary tree
#        1
#       /
#      2
#     /
#    3
root2 = TreeNode(1)
root2.left = TreeNode(2)
root2.left.left = TreeNode(3)

# Test case 3: Single node tree (Balanced)
#    1
root3 = TreeNode(1)

# Test case 4: Empty tree (Balanced)
root4 = None

solution = Solution()

# Running the test cases
print(solution.isBalanced(root1))  # Expected output: True (Balanced)
print(solution.isBalanced(root2))  # Expected output: False (Unbalanced)
print(solution.isBalanced(root3))  # Expected output: True (Balanced)
print(solution.isBalanced(root4))  # Expected output: True (Balanced)