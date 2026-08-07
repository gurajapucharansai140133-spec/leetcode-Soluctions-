from collections import Counter

class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0
        
        count = Counter(s)
        
        for char, freq in count.items():
            if freq < k:
                # split on this character and recurse on each piece
                return max(self.longestSubstring(piece, k) for piece in s.split(char))
        
        # every character in s appears at least k times
        return len(s)
