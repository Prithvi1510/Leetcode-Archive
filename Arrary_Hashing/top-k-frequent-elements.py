class Solution(object):
    def naivetopKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        # Step 1: Build the frequency dictionary
        frequency_dict = {}
        for num in nums:
            if num in frequency_dict:
                frequency_dict[num] += 1
            else:
                frequency_dict[num] = 1
        
        sorted_items = sorted(frequency_dict.items(), key=lambda item: item[1], reverse=True)
        
        top_k_elements = [item[0] for item in sorted_items[:k]]
        
        return top_k_elements

# Example usage:
solution = Solution()
print(solution.naivetopKFrequent([1,1,1,2,2,3], 2))  # Output: [1, 2]
print(solution.naivetopKFrequent([1], 1))            # Output: [1]

