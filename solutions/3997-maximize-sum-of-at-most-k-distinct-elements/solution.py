class Solution:
    def maxKDistinct(self, nums, k):
        unique_sorted = sorted(set(nums), reverse=True)
        return unique_sorted[:k]
