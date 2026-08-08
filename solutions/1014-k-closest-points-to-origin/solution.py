import random

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        def dist(p):
            return p[0] ** 2 + p[1] ** 2

        def quickselect(left, right):
            if left >= right:
                return
            pivot_dist = dist(points[random.randint(left, right)])
            i, j = left, right
            while i <= j:
                while dist(points[i]) < pivot_dist:
                    i += 1
                while dist(points[j]) > pivot_dist:
                    j -= 1
                if i <= j:
                    points[i], points[j] = points[j], points[i]
                    i += 1
                    j -= 1
            if k - 1 <= j:
                quickselect(left, j)
            elif k - 1 >= i:
                quickselect(i, right)

        quickselect(0, len(points) - 1)
        return points[:k]
        
