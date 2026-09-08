class Solution:
    def earliestFinishTime(self, landStartTime, landDuration, waterStartTime, waterDuration):
        best = float('inf')
        
        n = len(landStartTime)
        m = len(waterStartTime)
        
        # Plan: land ride i first, then water ride j
        for i in range(n):
            land_finish = landStartTime[i] + landDuration[i]
            for j in range(m):
                water_start = max(land_finish, waterStartTime[j])
                finish = water_start + waterDuration[j]
                best = min(best, finish)
        
        # Plan: water ride j first, then land ride i
        for j in range(m):
            water_finish = waterStartTime[j] + waterDuration[j]
            for i in range(n):
                land_start = max(water_finish, landStartTime[i])
                finish = land_start + landDuration[i]
                best = min(best, finish)
        
        return best
        
