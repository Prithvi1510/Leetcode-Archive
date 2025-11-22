from collections import deque
from typing import List



##Brute Force 
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = [] 
            
        def dfs(i,cur,total): 
            if total == target:
                res.append(cur.copy()) 
                return
            if(i > len(nums) or total > target): 
                return 
            
            cur.append(nums[i])
            dfs(i,cur,total)
            cur.pop() 
            dfs(i + 1, cur, total)
        
        dfs(0, [], 0)
        return res




##Back TRACKING OPTIMIZED

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return

            for j in range(i, len(nums)):
                if total + nums[j] > target:
                    return
                cur.append(nums[j])
                dfs(j, cur, total + nums[j])
                cur.pop()

        dfs(0, [], 0)
        return res