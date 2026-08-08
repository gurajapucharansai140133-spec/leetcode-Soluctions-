class Solution:
    def beautifulArray(self, n: int) -> list[int]:
        memo = {1: [1]}

        def solve(n):
            if n in memo:
                return memo[n]

            odds = solve((n + 1) // 2)      # ceil(n/2) odd numbers
            evens = solve(n // 2)           # floor(n/2) even numbers

            result = [2 * x - 1 for x in odds] + [2 * x for x in evens]
            memo[n] = result
            return result

        return solve(n)
