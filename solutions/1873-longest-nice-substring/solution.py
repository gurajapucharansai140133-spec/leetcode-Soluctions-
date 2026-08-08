class Solution:
    def longestNiceSubstring(self, s: str) -> str:
        if len(s) < 2:
            return ""
        
        char_set = set(s)
        for i, c in enumerate(s):
            if c.swapcase() in char_set:
                continue
            # c is the "bad" character, split and recurse
            left = self.longestNiceSubstring(s[:i])
            right = self.longestNiceSubstring(s[i+1:])
            return left if len(left) >= len(right) else right
        
        return s
