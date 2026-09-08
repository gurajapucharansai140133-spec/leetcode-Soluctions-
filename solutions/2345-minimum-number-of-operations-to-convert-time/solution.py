class Solution:
    def convertTime(self, current, correct):
        def toMinutes(t):
            h, m = t.split(':')
            return int(h) * 60 + int(m)
        
        diff = toMinutes(correct) - toMinutes(current)
        
        operations = 0
        for step in [60, 15, 5, 1]:
            operations += diff // step
            diff %= step
        
        return operations
        
