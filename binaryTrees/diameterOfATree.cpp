#include <iostream>
#include <algorithm>
#include <stack>
#include <unordered_map>

struct TreeNode
{
    int val;
    TreeNode *left;
    TreeNode *right;

    // default constructor
    TreeNode() : val(0), left(nullptr), right(nullptr) {}

    // constructor with value
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}

    // constructor with value + children
    TreeNode(int x, TreeNode *leftNode, TreeNode *rightNode)
        : val(x), left(leftNode), right(rightNode) {}
};

class Solution
{
public:
    int BruteForcediameterOfBinaryTree(TreeNode *root)
    {

        if (!root)
        {
            return 0;
        }

        int leftHeight = maxHeight(root->left);
        int rightHeight = maxHeight(root->right);
        int diameter = leftHeight + rightHeight;

        int sub = std::max(BruteForcediameterOfBinaryTree(root->left), BruteForcediameterOfBinaryTree(root->right));

        return std::max(diameter, sub);
    }

    int maxHeight(TreeNode *root)
    {
        if (!root)
            return 0;

        return (1 + std::max(maxHeight(root->left), maxHeight(root->right)));
    }

    // DFS version
    int diameterOfBinaryTree(TreeNode *root)
    {
        int res = 0;
        dfs(root, res);
        return res;
    }

    int diameterOfIterativeBinaryTree(TreeNode* root) {
        std::unordered_map<TreeNode*, std::pair<int, int>> mp;
        mp[nullptr] = {0, 0};
        std::stack<TreeNode*> stack;
        stack.push(root);

        while (!stack.empty()) {
            TreeNode* node = stack.top();

            if (node->left && mp.find(node->left) == mp.end()) {
                stack.push(node->left);
            } else if (node->right && mp.find(node->right) == mp.end()) {
                stack.push(node->right);
            } else {
                node = stack.top();
                stack.pop();

                auto[leftHeight, leftDiameter] = mp[node->left];
                auto[rightHeight, rightDiameter] = mp[node->right];

                int height = 1 + std::max(leftHeight, rightHeight);
                int diameter = std::max(leftHeight + rightHeight,
                               std::max(leftDiameter, rightDiameter));

                mp[node] = {height, diameter};
            }
        }
        return mp[root].second;
    }

private:
    int dfs(TreeNode* root, int& res ){ 
        if(!root) { 
            return 0;    
        }

        int left = dfs(root->left, res); 
        int right = dfs(root-> right , res); 
        res = std::max(res, left , right) ; 

        return 1 + std::max(left,right);
    }
};
