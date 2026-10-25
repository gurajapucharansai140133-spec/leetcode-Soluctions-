class Solution:
    def closedIsland(self, grid):
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])

        def dfs(r, c):
            # If out of bounds, it's not closed
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return False
            # Water (1) acts as a valid boundary
            if grid[r][c] == 1:
                return True

            # Mark land (0) as visited by turning it to water (1)
            grid[r][c] = 1

            # Traverse all 4 directions using single-pipe & to evaluate all paths fully
            top = dfs(r - 1, c)
            bottom = dfs(r + 1, c)
            left = dfs(r, c - 1)
            right = dfs(r, c + 1)

            return top and bottom and left and right

        # 1. Eliminate all land connected to outer edges
        for r in range(rows):
            for c in range(cols):
                if (
                    r == 0 or r == rows - 1 or c == 0 or c == cols - 1
                ) and grid[r][c] == 0:
                    dfs(r, c)

        # 2. Count remaining enclosed islands
        count = 0
        for r in range(1, rows - 1):
            for c in range(1, cols - 1):
                if grid[r][c] == 0:
                    dfs(r, c)
                    count += 1

        return count
