class Solution:
    def minDeletion(self, s, k):
        from collections import Counter
        
        freq = list(Counter(s).values())
        freq.sort()
        
        num_distinct = len(freq)
        if num_distinct <= k:
            return 0
        
        # Remove entire characters with smallest frequencies first
        chars_to_remove = num_distinct - k
        return sum(freq[:chars_to_remove])
