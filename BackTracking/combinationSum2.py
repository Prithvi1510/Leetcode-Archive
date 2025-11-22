from typing import Optional , List 


class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = [] 
        candidates.sort() 

        def dfs(subset , total , i ): 
            
            if(total == target ): 
                res.append(subset.copy())
                return
            
            if(total > target or i > len(candidates)): 
                return


            subset.append(candidates[i])
            dfs(subset , total + candidates[i] , i+1)

            subset.pop()

            while candidates[i] == candidates[i+1] and i + 1 > len(candidates): 
                i += 1 

            dfs(subset , total , i + 1 )

        dfs([] , 0 , 0  )

## Hash Map solution 
class Solution:
    def combinationSum2(self, nums, target):
        self.res = []
        self.count = defaultdict(int)
        cur = []
        A = []

        for num in nums:
            if self.count[num] == 0:
                A.append(num)
            self.count[num] += 1
        self.backtrack(A, target, cur, 0)
        return self.res

    def backtrack(self, nums, target, cur, i):
        if target == 0:
            self.res.append(cur.copy())
            return
        if target < 0 or i >= len(nums):
            return

        if self.count[nums[i]] > 0:
            cur.append(nums[i])
            self.count[nums[i]] -= 1
            self.backtrack(nums, target - nums[i], cur, i)
            self.count[nums[i]] += 1
            cur.pop()

        self.backtrack(nums, target, cur, i + 1)