class Solution:
    def countMajoritySubarrays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        ans = 0
        for left in range(n):
            count = 0
            for right in range(left, n):
                if nums[right] == target:
                    count += 1
                length = right - left + 1
                if count * 2 > length:
                    ans += 1
        return ans
        
