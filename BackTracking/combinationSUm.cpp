#include <vector> 

using namespace std; 

// Brute Force 
class Solution {
    public:
        vector<vector<int>> combinationSum(vector<int>& nums, int target) {
            vector<vector<int>> res ;
            vector<int> subset; 

            return res ; 
        };
    private: 
        void dfs(vector<vector<int>>& res , vector<int> &subset , vector<int> & nums , int target , int i){ 
            if(i > nums.size()  || target < 0){ 
                return ; 
            }

            if(target == 0 ){ 
                res.push_back(subset); 
                return ; 
            }

            subset.push_back(nums[i]); 
            dfs(res, subset , nums , target - nums[i] , i); 
            subset.pop_back(); 
            dfs(res, subset , nums , target - nums[i] , i+1); 


        };
};
