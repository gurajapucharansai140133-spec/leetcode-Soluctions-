class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        sorted_nums = sorted(nums)
        
        mid = (n + 1) // 2  # size of the smaller half
        small_half = sorted_nums[:mid][::-1]   # reversed smaller half
        large_half = sorted_nums[mid:][::-1]   # reversed larger half
        
        # place small_half at even indices, large_half at odd indices
        nums[::2] = small_half
        nums[1::2] = large_half
