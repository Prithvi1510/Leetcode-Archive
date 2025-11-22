from typing import List
import math

#Check the c solution
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows,cols = len(matrix) - 1 , len(matrix[0]) - 1

        if(matrix[0][0] > target and matrix[rows][cols] < target): 
            return False 
        
        low_row , high_row = 0 , rows
        while(low_row < high_row): 
            mid_row = low_row + math.floor((high_row - low_row)/2)

            if(matrix[mid_row][cols] < target ): 
                low_row = mid_row +  1 
            else: 
                high_row = mid_row

        target_row = low_row 

        low_col, high_col = 0, cols

        while(low_col < high_col): 
            mid_col = low_col + math.floor((high_col - low_col)/2)

            if(matrix[target_row][mid_col] < target ): 
                low_col = mid_col + 1 
            else:
                high_col = mid_col
        
        target_col = low_col 

        if(matrix[target_row][target_col] == target): return True 
        else : return False 


print(Solution().searchMatrix(matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]] , target= 3 ))