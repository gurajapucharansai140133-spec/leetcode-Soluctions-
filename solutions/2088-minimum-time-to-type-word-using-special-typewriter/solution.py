class Solution:
    def minTimeToType(self, word):
        time = 0
        current = 'a'
        
        for ch in word:
            diff = abs(ord(ch) - ord(current))
            move = min(diff, 26 - diff)
            time += move + 1  # +1 for typing the character
            current = ch
        
        return time
        
