from typing import List   

class Solution:
    def findDuplicate(self, nums: List[int]) -> int:

        slow,fast = 0,0 

        while True: 

            slow = nums[slow]
            fast = nums[nums[slow]]

            if fast==slow: 
                break 
        
        slow2 = 0 
        while True: 
            slow = nums[slow]
            slow2 = nums[slow]

            if slow== slow2:
                return slow2 
            