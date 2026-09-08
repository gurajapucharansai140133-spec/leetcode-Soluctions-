class Solution:
    def largestSumAfterKNegations(self, nums, k):
        nums.sort()
        
        i = 0
        n = len(nums)
        
        # Flip negative numbers first, from smallest (most negative) upward
        while i < n and k > 0 and nums[i] < 0:
            nums[i] = -nums[i]
            i += 1
            k -= 1
        
        total = sum(nums)
        
        # If k remains and is odd, subtract twice the smallest element
        if k % 2 == 1:
            total -= 2 * min(nums)
        
        return total
        
