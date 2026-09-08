class Solution:
    def splitNum(self, num):
        digits = sorted(str(num))
        
        num1 = digits[0::2]
        num2 = digits[1::2]
        
        return int(''.join(num1)) + int(''.join(num2))
        
