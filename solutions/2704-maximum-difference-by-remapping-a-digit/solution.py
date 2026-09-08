class Solution:
    def minMaxDifference(self, num):
        s = str(num)
        
        # Maximum: find the first digit that isn't '9', remap it to '9' everywhere
        max_digit = None
        for ch in s:
            if ch != '9':
                max_digit = ch
                break
        max_num = s if max_digit is None else s.replace(max_digit, '9')
        
        # Minimum: remap the first digit of the number to '0' everywhere
        min_num = s.replace(s[0], '0')
        
        return int(max_num) - int(min_num)
