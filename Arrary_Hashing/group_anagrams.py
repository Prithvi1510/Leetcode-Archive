from typing import List, Dict

class Solution(object):
    def doubleString(self,str , strToCompare): 
        appendedString = str + str 
        if(strToCompare in appendedString ): 
            return True
        else: 
            return False 
    
    def naivegroupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        indexArrary = [False] * len(strs)
        outputList = []
        for i in range(0,len(strs)):
            if(indexArrary[i] == False): 
                tempList = [] 
                tempList.append(strs[i])
                for j in range(i +  1 , len(strs)):
                    if(self.doubleString(strs[j] , strs[i])): 
                        indexArrary[j] = True
                        tempList.append(strs[j])
                
                outputList.append(tempList)

        return outputList
    
    #Use a dict_Map for this with sorting alogrithm make your own sorting alogrithm 
    
    # def groupAnagrams(self, a: List[str]) -> List[List[str]]:
    #     return [[*g] for _, g in groupby(sorted(a, key=sorted), sorted)]

solution = Solution()
strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(solution.naivegroupAnagrams(strs))