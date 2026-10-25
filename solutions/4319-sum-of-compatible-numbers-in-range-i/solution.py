class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        ans = 0
        # Iterate over valid positive integers x in range [max(1, n - k), n + k]
        for x in range(max(1, n - k), n + k + 1):
            if (n & x) == 0:
                ans += x
        return ans
