from bisect import bisect_right
from typing import List

class Solution:
    def countElements(self, nums: List[int], k: int) -> int:
        n = len(nums)
        sorted_nums = sorted(nums)
        ans = 0
        for x in nums:
            greater_count = n - bisect_right(sorted_nums, x)
            if greater_count >= k:
                ans += 1
        return ans
        
