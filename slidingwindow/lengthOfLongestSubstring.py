class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        left = 0 
        charSet = set() 
        max  = 0

        for right in range(n):
            if(s[right] not in charSet): 
                charSet.add(s[right])
                max = max(max, right + left - 1 )  
            else: 
                while(s[right]  in charSet):
                    charSet.remove(s[left])
                    left += 1 
                
                charSet.add(s[right])
        
        return max 
