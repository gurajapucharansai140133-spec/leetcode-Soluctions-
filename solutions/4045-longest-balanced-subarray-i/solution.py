class Solution:
    def longestBalanced(self, nums: list[int]) -> int:
        n = len(nums)
        ans = 0
        for left in range(n):
            evens = set()
            odds = set()
            for right in range(left, n):
                v = nums[right]
                if v % 2 == 0:
                    evens.add(v)
                else:
                    odds.add(v)
                if len(evens) == len(odds):
                    ans = max(ans, right - left + 1)
        return ans
