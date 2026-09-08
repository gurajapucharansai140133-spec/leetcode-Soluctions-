class Solution:
    def minSubsequence(self, nums):
        nums.sort(reverse=True)
        
        total = sum(nums)
        subseq_sum = 0
        result = []
        
        for num in nums:
            result.append(num)
            subseq_sum += num
            if subseq_sum > total - subseq_sum:
                break
        
        return result
        
