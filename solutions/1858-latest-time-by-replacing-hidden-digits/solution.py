class Solution:
    def maximumTime(self, time):
        t = list(time)
        
        # Hour tens digit (index 0)
        if t[0] == '?':
            if t[1] == '?' or t[1] <= '3':
                t[0] = '2'
            else:
                t[0] = '1'
        
        # Hour units digit (index 1)
        if t[1] == '?':
            if t[0] == '2':
                t[1] = '3'
            else:
                t[1] = '9'
        
        # Minute tens digit (index 3)
        if t[3] == '?':
            t[3] = '5'
        
        # Minute units digit (index 4)
        if t[4] == '?':
            t[4] = '9'
        
        return ''.join(t)
        
