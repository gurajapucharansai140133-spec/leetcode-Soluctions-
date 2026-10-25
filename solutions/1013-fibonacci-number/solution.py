class Solution:
    def fib(self, n):
        if n <= 1:
            return n

        prev1, prev2 = 0, 1

        for _ in range(2, n + 1):
            current = prev1 + prev2
            prev1 = prev2
            prev2 = current

        return prev2
