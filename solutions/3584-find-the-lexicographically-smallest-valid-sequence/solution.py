class Solution:
    def validSequence(self, word1: str, word2: str) -> List[int]:
        n, m = len(word1), len(word2)
        
        # suf[i] = number of trailing characters of word2 that can be matched
        # exactly (0 changes) as a subsequence using word1[i:], matched greedily from the back
        suf = [0] * (n + 1)
        j = m
        for i in range(n - 1, -1, -1):
            if j > 0 and word1[i] == word2[j - 1]:
                j -= 1
            suf[i] = m - j
        
        result = []
        j = 0
        used_change = False
        
        for i in range(n):
            if j < m and word1[i] == word2[j]:
                result.append(i)
                j += 1
            elif j < m and not used_change and suf[i + 1] >= m - j - 1:
                # Change word1[i] to word2[j]; remaining word2[j+1:] must be
                # fully matchable (0 more changes) using word1[i+1:]
                result.append(i)
                j += 1
                used_change = True
            # else: skip this index
        
        return result if j == m else []
        
