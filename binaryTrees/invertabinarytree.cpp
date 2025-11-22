#include <iostream>
using namespace std;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    TreeNode* invertTree(TreeNode* root) {
        if (!root) {
            return nullptr;
        }

        // swap children
        TreeNode* temp = root->left;
        root->left = root->right;
        root->right = temp;

        // recurse
        invertTree(root->left);
        invertTree(root->right);

        return root;
    }
};

// Helper function: preorder traversal to print the tree
void preorder(TreeNode* root) {
    if (!root) return;
    cout << root->val << " ";
    preorder(root->left);
    preorder(root->right);
}

int main() {
    // Build sample tree:
    //       1
    //      / \
    //     2   3
    //    / \
    //   4   5

    TreeNode* root = new TreeNode(1);
    root->left = new TreeNode(2);
    root->right = new TreeNode(3);
    root->left->left = new TreeNode(4);
    root->left->right = new TreeNode(5);

    cout << "Original tree (preorder): ";
    preorder(root);
    cout << endl;

    Solution sol;
    sol.invertTree(root);

    cout << "Inverted tree (preorder): ";
    preorder(root);
    cout << endl;

    return 0;
}