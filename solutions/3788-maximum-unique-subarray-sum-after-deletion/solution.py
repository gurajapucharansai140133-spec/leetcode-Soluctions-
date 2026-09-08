class Solution:
    def maxSum(self, nums):
        unique = set(nums)
        positive_sum = sum(x for x in unique if x > 0)
        
        if positive_sum > 0:
            return positive_sum
        else:
            return max(unique)
