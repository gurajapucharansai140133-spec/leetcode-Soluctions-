class Solution:
    def canThreePartsEqualSum(self, arr):
        total = sum(arr)
        
        if total % 3 != 0:
            return False
        
        target = total // 3
        count = 0
        running = 0
        n = len(arr)
        
        for i in range(n):
            running += arr[i]
            if running == target and i < n - 1:
                count += 1
                running = 0
                if count == 2:
                    return True
        
        return False
        
