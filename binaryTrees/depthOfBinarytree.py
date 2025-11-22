from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        # Recursively compute the depth of each subtree and return the maximum
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        return max(left_depth, right_depth) + 1  # Add 1 for the current node

    def inOrderTraversal(self, root: Optional[TreeNode], depth=0):
        if root is None:
            return
        
        self.inOrderTraversal(root.left, depth + 1)
        print(f'Value = {root.val}, depth = {depth}')
        self.inOrderTraversal(root.right, depth + 1)



node17 = TreeNode(17)
node13 = TreeNode(13, node17)
node14 = TreeNode(14)
node8 = TreeNode(8, node13, node14)
node9 = TreeNode(9)
node10 = TreeNode(10)
node11 = TreeNode(11)
node12 = TreeNode(12)
node4 = TreeNode(4, node8, node9)
node5 = TreeNode(5, node10, node11)
node6 = TreeNode(6)
node7 = TreeNode(7, None, node12)
node2 = TreeNode(2, node4, node5)
node3 = TreeNode(3, node6, node7)
root1 = TreeNode(1, node2, node3)

# Create an instance of Solution
solution = Solution()

# Test maxDepth
print("Max Depth:", solution.maxDepth(root1))

# Test inOrderTraversal
print("In-Order Traversal:")
solution.inOrderTraversal(root1)