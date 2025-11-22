from typing import List

class Solution:

    def naivedailyTemperatures(self, temperatures: List[int]) -> List[int]:

        warmTempList = [0]*len(temperatures)

        for i in range(0,len(temperatures)): 
            for j in range(i+1, len(temperatures)): 
                
                if(temperatures[j] > temperatures[i]):
                    warmTempList[i] = j - i 
                    break

        return warmTempList

    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        warmTempList = [0]*len(temperatures)
        stack = []

        for i in range(0,len(temperatures)): 

            if(stack == []):
                stack.append([temperatures[i] , i])
                continue 

            if(stack[-1][0] < temperatures[i]):
                while(stack !=  [] ): 
                    if(stack[-1][0] >= temperatures[i]): 
                        break
                    
                    warmTempList[stack[-1][1]] = i - stack[-1][1]
                    stack.pop() 

            stack.append([temperatures[i] , i])
        
        return warmTempList


# Test cases
def test_naivedailyTemperatures():
    # Test case 1: Normal case
    testClass = Solution()

    temperatures1 = [73, 74, 75, 71, 69, 72, 76, 73]
    expected_output1 = [1, 1, 4, 2, 1, 1, 0, 0]
    result1 = testClass.dailyTemperatures(temperatures1)
    print(f"Test case 1: {result1 == expected_output1}, Result: {result1}")
    
    # Test case 2: All temperatures decreasing
    temperatures2 = [90, 85, 80, 75]
    expected_output2 = [0, 0, 0, 0]  # No warmer days ahead
    result2 = testClass.dailyTemperatures(temperatures2)
    print(f"Test case 2: {result2 == expected_output2}, Result: {result2}")
    
    # Test case 3: All temperatures increasing
    temperatures3 = [60, 62, 65, 70]
    expected_output3 = [1, 1, 1, 0]  # Warmer day follows each temperature except the last one
    result3 = testClass.dailyTemperatures(temperatures3)
    print(f"Test case 3: {result3 == expected_output3}, Result: {result3}")
    
    # Test case 4: Single day (no warmer temperature can exist)
    temperatures4 = [70]
    expected_output4 = [0]
    result4 = testClass.dailyTemperatures(temperatures4)
    print(f"Test case 4: {result4 == expected_output4}, Result: {result4}")

    # Test case 5: Repeated temperatures
    temperatures5 = [34,80,80,34,34,80,80,80,80,34]
    expected_output5 = [1,0,0,2,1,0,0,0,0,0]
    result5 = testClass.dailyTemperatures(temperatures5)
    print(f"Test case 5: {result5 == expected_output5}, Result: {result5}")

# Run the test cases
test_naivedailyTemperatures()