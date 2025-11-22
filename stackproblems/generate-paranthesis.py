from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = [] 

        def generateString(open:int , close:int, string:str , n:int): 

            if(len(string) == 2*n): 
                res.append(string)
            
            if(open<n): 
                generateString(open+ 1 , close , string + '(' , n)
            
            if(close<open):
                generateString(open, close+1 , string  +')', n)
            
        generateString(0,0,"" , n)

        return res