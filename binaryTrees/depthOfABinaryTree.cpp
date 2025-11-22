#include <iostream>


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



