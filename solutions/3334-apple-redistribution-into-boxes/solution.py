class Solution:
    def minimumBoxes(self, apple, capacity):
        total_apples = sum(apple)
        capacity.sort(reverse=True)
        
        count = 0
        used = 0
        for c in capacity:
            if used >= total_apples:
                break
            used += c
            count += 1
        
        return count
