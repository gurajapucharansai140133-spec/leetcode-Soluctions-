class Solution:
    def answerQueries(self, nums, queries):
        nums.sort()
        
        prefix = []
        total = 0
        for num in nums:
            total += num
            prefix.append(total)
        
        import bisect
        result = []
        for q in queries:
            idx = bisect.bisect_right(prefix, q)
            result.append(idx)
        
        return result
