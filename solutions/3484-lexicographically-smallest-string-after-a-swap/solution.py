class Solution:
    def getSmallestString(self, s):
        chars = list(s)
        n = len(chars)
        
        for i in range(n - 1):
            a, b = chars[i], chars[i + 1]
            if int(a) % 2 == int(b) % 2 and a > b:
                chars[i], chars[i + 1] = chars[i + 1], chars[i]
                break
        
        return ''.join(chars)
