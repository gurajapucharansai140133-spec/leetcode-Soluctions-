class NumArray:
    def __init__(self, nums: list[int]):
        self.n = len(nums)
        self.nums = [0] * self.n          # keep track of current values
        self.tree = [0] * (self.n + 1)    # 1-indexed BIT
        
        for i, num in enumerate(nums):
            self.update(i, num)
    
    def update(self, index: int, val: int) -> None:
        delta = val - self.nums[index]
        self.nums[index] = val
        
        i = index + 1  # BIT is 1-indexed
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)  # move to next index that covers this range
    
    def _prefix_sum(self, index: int) -> int:
        # sum of nums[0..index] (0-indexed, inclusive)
        i = index + 1
        total = 0
        while i > 0:
            total += self.tree[i]
            i -= i & (-i)  # move to parent
        return total
    
    def sumRange(self, left: int, right: int) -> int:
        return self._prefix_sum(right) - (self._prefix_sum(left - 1) if left > 0 else 0)
