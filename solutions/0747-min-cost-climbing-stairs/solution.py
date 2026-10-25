class Solution:
    def minCostClimbingStairs(self, cost):
        # We start at step index 0 or 1, so the cost to reach step 0 and 1 is their initial cost
        prev2, prev1 = cost[0], cost[1]

        for i in range(2, len(cost)):
            curr = cost[i] + min(prev1, prev2)
            prev2 = prev1
            prev1 = curr

        # We can reach the top from either of the last two steps
        return min(prev1, prev2)
