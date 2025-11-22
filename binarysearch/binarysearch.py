from typing import List
import math
#Great Article on Binary search and what not to do for infinity loops https://leetcode.com/problems/binary-search/solutions/423162/binary-search-101/
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left , right =  0 , len(nums) - 1
        while(left < right): 
            mid = left + math.floor((right - left)/2)
            if(nums[mid] < target): 
                left = mid + 1
            else: 
                right = mid
        
        if(target == nums[left]):
            return left
        else: 
            return -1

print(Solution().search(nums = [-1,0,3,5,9,12] , target= 9))