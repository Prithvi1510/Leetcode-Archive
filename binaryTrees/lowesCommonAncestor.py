class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        cur = root 
        while cur: 
            if(p.val < root.val  and q.val < root.val): 
                cur = cur.left
            if(q.val > root.val and p.val > root.val): 
                cur = cur.right
            else:
                return cur
    


