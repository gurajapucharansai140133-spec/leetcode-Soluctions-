class Solution:
    def minCostToMoveChips(self, position):
        odd = sum(1 for p in position if p % 2 == 1)
        even = len(position) - odd
        return min(odd, even)
        
