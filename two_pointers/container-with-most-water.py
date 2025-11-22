from typing import List , Dict

class Solution:
    def maxArea(self, height: List[int]) -> int:
        maxValue =  -2147483647
        i , j = 0 , len(height) - 1

        while(i< j):
            maxValue = max(maxValue, min(height[i] , height[j]) * ( j - i))
            if(height[i] > height[j]): j-=1 
            else: i+=1
        
        return maxValue

    def naivemaxArea(self, height: List[int]) -> int:
            maxValue = -2147483647
            cacheList = [[0 for _ in range(0 , len(height))] for _ in range(0 , len(height))]  
            
            for i in range(0, len(height)):
                for j in range(i, len(height)): 
                    value = min(height[i] , height[j]) * (j - i)
                    maxValue = max(maxValue, value)
                    cacheList[i][j] = min(height[i] , height[j]) * ( j - i)
            
            # print(cacheList)
            return maxValue
    
    def fastest(self, height: List[int]) -> int:
        l = 0
        r = len(height)-1
        vol = 0
        max_height =max(height)
        while l < r:
            vol = max(vol, min(height[l], height[r]) * (r - l))
            
            if vol>max_height*(r-l):
                break
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return vol


print(Solution().fastest( height = [1,8,6,2,5,4,8,3,7]))