class Solution:
    def isPalindrome(self, s: str) -> bool:
        start  , end = 0 , len(s) - 1

        while start <= end : 
            if(s[start].isalnum() != True): 
                start +=1
                continue 
            if(s[end].isalnum() != True): 
                end -=1
                continue 

            if(s[end].lower() != s[start].lower()): 
                return False
            else:
                end -= 1 
                start += 1

        return True 

