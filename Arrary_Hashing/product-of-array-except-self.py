class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        n = len(nums)
        ans = [0] * n
        left_product = [0] * n
        right_product = [0] * n

        # Initialize left_product
        left_product[0] = 1
        for i in range(1, n):
            left_product[i] = left_product[i - 1] * nums[i - 1]

        # Initialize right_product
        right_product[n - 1] = 1
        for i in range(n - 2, -1, -1):
            right_product[i] = right_product[i + 1] * nums[i + 1]

        # Calculate the result
        for i in range(n):
            ans[i] = left_product[i] * right_product[i]

        return ans


