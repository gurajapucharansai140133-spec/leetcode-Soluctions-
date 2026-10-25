class Solution:
    def countBits(self, n):
        ans = [0] * (n + 1)

        for i in range(1, n + 1):
            # ans[i] = ans[i >> 1] + (i & 1)
            # Dividing by 2 (i >> 1) reuses previous computations,
            # and (i & 1) adds 1 if the number is odd.
            ans[i] = ans[i >> 1] + (i & 1)

        return ans
