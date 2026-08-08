class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        total = 0
        cur_max, max_sum = 0, nums[0]
        cur_min, min_sum = 0, nums[0]

        for num in nums:
            total += num

            cur_max = max(cur_max + num, num)
            max_sum = max(max_sum, cur_max)

            cur_min = min(cur_min + num, num)
            min_sum = min(min_sum, cur_min)

        if max_sum < 0:
            # all elements are negative
            return max_sum

        return max(max_sum, total - min_sum)
        
