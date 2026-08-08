class Solution:
    def kthLargestNumber(self, nums: List[str], k: int) -> str:
        def compare(a, b):
            if len(a) != len(b):
                return len(a) - len(b)
            if a < b:
                return -1
            elif a > b:
                return 1
            return 0
        
        nums.sort(key=functools.cmp_to_key(compare), reverse=True)
        return nums[k-1]
        
