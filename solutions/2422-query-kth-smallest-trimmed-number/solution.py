class Solution:
    def smallestTrimmedNumbers(self, nums: List[str], queries: List[List[int]]) -> List[int]:
        n = len(nums)
        answer = []
        
        for k, trim in queries:
            # Trim each number to its rightmost 'trim' digits, keep track of original index
            trimmed = [(nums[i][-trim:], i) for i in range(n)]
            # Sort by trimmed value (lexicographic works since same length), then by index
            trimmed.sort(key=lambda x: (x[0], x[1]))
            answer.append(trimmed[k-1][1])
        
        return answer
        
