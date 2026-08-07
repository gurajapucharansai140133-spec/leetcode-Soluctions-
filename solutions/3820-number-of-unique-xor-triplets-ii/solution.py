class Solution:
    def uniqueXorTriplets(self, nums: list[int]) -> int:
        unique = list(set(nums))
        n = len(unique)
        
        # Step 1: compute all pairwise XORs (including a^a = 0)
        pair_xor = set()
        for i in range(n):
            for j in range(i, n):
                pair_xor.add(unique[i] ^ unique[j])
        
        # Step 2: combine pairwise XORs with each unique value
        result = set()
        for p in pair_xor:
            for c in unique:
                result.add(p ^ c)
        
        return len(result)
