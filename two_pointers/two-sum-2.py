from typing import List
from math import ceil
class Solution1:
    def naivetwoSum(self, numbers: List[int], target: int) -> List[int]:
        
        rArray =[]

        for i in range(0,len(numbers)): 
            for j in range(i+1,len(numbers)):
                if (numbers[i]  + numbers[j] == target):
                    rArray.append(i+1)
                    rArray.append(j+1)
                    return rArray
        
        return rArray


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        rArray = [0] * 2
        left, right = 0, len(numbers) - 1

        while left < right:
            current_sum = numbers[left] + numbers[right]

            if current_sum == target:
                rArray[0], rArray[1] = left + 1, right + 1
                return rArray

            if current_sum > target:
                right -= 1
            else:
                left += 1

        return rArray

'''
# two-pointer
def twoSum1(self, numbers, target):
    l, r = 0, len(numbers)-1
    while l < r:
        s = numbers[l] + numbers[r]
        if s == target:
            return [l+1, r+1]
        elif s < target:
            l += 1
        else:
            r -= 1
 
# dictionary           
def twoSum2(self, numbers, target):
    dic = {}
    for i, num in enumerate(numbers):
        if target-num in dic:
            return [dic[target-num]+1, i+1]
        dic[num] = i
 
# binary search        
def twoSum(self, numbers, target):
    for i in xrange(len(numbers)):
        l, r = i+1, len(numbers)-1
        tmp = target - numbers[i]
        while l <= r:
            mid = l + (r-l)//2
            if numbers[mid] == tmp:
                return [i+1, mid+1]
            elif numbers[mid] < tmp:
                l = mid+1
            else:
                r = mid-1
'''
print(Solution1().naivetwoSum(numbers= [3,24,50,79,88,150,345] , target = 200))
print(Solution().twoSum(numbers=[3,24,50,79,88,150,345], target= 200))