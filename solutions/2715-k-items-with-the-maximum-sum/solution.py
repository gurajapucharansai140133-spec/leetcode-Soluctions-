class Solution:
    def kItemsWithMaximumSum(self, numOnes, numZeros, numNegOnes, k):
        # Take as many 1s as possible first
        take_ones = min(numOnes, k)
        k -= take_ones
        
        # Then take zeros (no effect on sum)
        take_zeros = min(numZeros, k)
        k -= take_zeros
        
        # Then take -1s (forced, whatever remains)
        take_neg_ones = k
        
        return take_ones - take_neg_ones
        
