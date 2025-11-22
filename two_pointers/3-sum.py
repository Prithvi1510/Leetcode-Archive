from typing import List, Dict


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        nums.sort() 
        for i in range(0, len(nums)):
            if nums[i] > 0:
                continue 

            left = i+ 1 
            right = len(nums) - 1
            while left < right : 
                if(nums[i] == nums[i-1]): break
                sum = nums[i] + nums[left] + nums[right] 

                
                if(sum > 0 ): right -= 1 
                elif(sum < 0 ): left += 1 
                else:
                    res.append([nums[i] , nums[left] , nums[right] ])
                    left_occurence = nums[left]
                    right_occurence = nums[right]

                     

                    while(left < right and nums[left] == left_occurence ):
                        left +=1
                    
                    while(left < right and nums[right] == right_occurence):
                        right -= 1


        return res 


                
print(Solution().threeSum(nums = [0,0,0]))