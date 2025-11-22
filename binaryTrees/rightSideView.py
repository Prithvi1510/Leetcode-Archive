from typing import Optional , List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        
        if root is None:
            return None 

        result = [] 
        if(not root):
            result.append(root.val) 



# class Solution {
# public:
#     vector<int> rightSideView(TreeNode* root) {
#         vector<int> res;
#         queue<TreeNode*> q;
#         q.push(root);

#         while (!q.empty()) {
#             TreeNode* rightSide = nullptr;
#             int qLen = q.size();

#             for (int i = 0; i < qLen; i++) {
#                 TreeNode* node = q.front();
#                 q.pop();
#                 if (node) {
#                     rightSide = node;
#                     q.push(node->left);
#                     q.push(node->right);
#                 }
#             }
#             if (rightSide) {
#                 res.push_back(rightSide->val);
#             }
#         }
#         return res;
#     }
# };