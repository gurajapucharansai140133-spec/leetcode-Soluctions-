class Solution:
    def maximumOddBinaryNumber(self, s):
        ones = s.count('1')
        zeros = len(s) - ones
        
        # (ones - 1) 1's at the front, then all zeros, then one '1' at the end
        return '1' * (ones - 1) + '0' * zeros + '1'
