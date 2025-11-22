from typing import List
import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left , right = 1 , max(piles) + 1
        res = 9999999

        while left < right: 
            mid = left + math.floor((right - left)/2)
            hours = 0 
            for i in range(0, len(piles)):
                hours += math.ceil(piles[i]/mid)

            if hours <= h : 
                res = min(mid , res)
                right = mid
            else: 
                 left = mid + 1
        
        return res 

print(Solution().minEatingSpeed(piles=[25,10,23,4] , h= 4))
                