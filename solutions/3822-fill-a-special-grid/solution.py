class Solution:
    def specialGrid(self, n: int) -> List[List[int]]:
        size = 1 << n  # 2^n
        grid = [[0] * size for _ in range(size)]
        
        def fill(row, col, sz, start):
            if sz == 1:
                grid[row][col] = start
                return
            half = sz // 2
            quad_area = half * half
            # Top-right: smallest values
            fill(row, col + half, half, start)
            # Bottom-right: next values
            fill(row + half, col + half, half, start + quad_area)
            # Bottom-left: next values
            fill(row + half, col, half, start + 2 * quad_area)
            # Top-left: largest values
            fill(row, col, half, start + 3 * quad_area)
        
        fill(0, 0, size, 0)
        return grid
        
