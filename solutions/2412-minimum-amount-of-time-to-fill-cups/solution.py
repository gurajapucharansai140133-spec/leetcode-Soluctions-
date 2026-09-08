class Solution:
    def fillCups(self, amount):
        seconds = 0
        
        while sum(amount) > 0:
            amount.sort()
            if amount[2] == 0:
                break
            amount[2] -= 1
            if amount[1] > 0:
                amount[1] -= 1
            seconds += 1
        
        return seconds
        
