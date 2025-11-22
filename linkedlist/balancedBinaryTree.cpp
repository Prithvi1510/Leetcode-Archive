#include <iostream>
#include <vector>
#include <bits/stdc++.h>
#include <algorithm>

//  Definition for a binary tree node.
struct TreeNode
{
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};

// Brute Force solution
//  class Solution{
//      public:
//          bool isBalanced(TreeNode* root){

//             if (root == NULL) {
//                 return true ;
//             }

//             int leftDepth = maxDepth(root->left);
//             int rightDepth = maxDepth(root->right);
//             if(abs(rightDepth - leftDepth) > 1 ){
//                 return false;
//             }

//             return isBalanced(root->left) && isBalanced(root->right) ;

//         }

//         int maxDepth(TreeNode* root ) {
//             if(root == NULL) {
//                 return  0;
//             }

//             int leftDepth = maxDepth(root->left);
//             int rightDepth = maxDepth(root->right);

//             return std::max(leftDepth , rightDepth) + 1  ;
//         };
// };

// DFS Solution

class Solution
{
public:
    bool isBalanced(TreeNode *root)
    {
        std::vector<int> evaluation = dfs(root);
        return bool(evaluation[0]);
    }

private:
    std::vector<int> dfs(TreeNode *root)
    {
        if (!root)
        {
            return {1, 0};
        }

        std::vector<int> leftSubtree = dfs(root->left);
        std::vector<int> rightSubtree = dfs(root->right);

        int balance = leftSubtree[0] && rightSubtree[0] &&
                      (std::abs(leftSubtree[1] - rightSubtree[1]) <= 1);

        return {int(balance), std::max(leftSubtree[1] + 1, rightSubtree[1] + 1)};

        int balance = leftSubtree[0] && rightSubtree[0] &&
                      (std::abs(leftSubtree[1] - rightSubtree[1]) <= 1);

        return {balance ? 1 : 0, std::max(leftSubtree[1] + 1, rightSubtree[1] + 1)};
    }
};
