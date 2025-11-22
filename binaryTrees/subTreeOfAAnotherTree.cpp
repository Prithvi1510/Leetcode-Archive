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
    bool isSubtree(TreeNode* root , TreeNode* subtree) {

        if(!subtree){ 
            return true;
        }

        if(!root){ 
            return false; 
        }

        if(sameTree(root , subtree)){ 
            return true ;
        }

        return(isSubtree(root->left , root->left) || isSubtree(root->right , subtree->right));

    }

    bool sameTree(TreeNode* root, TreeNode* subtree){ 
        if(!subtree && !root){ return true ; }

        if(subtree && root && root->val == subtree->val) { 
            return (sameTree(root->left,subtree->left) && sameTree(root->right , subtree->right)); 
        }
        else 
        {
            return false;
        }
    }
};