class Solution:
    def minimumOperations(self, grid):
        m = len(grid)
        n = len(grid[0])
        operations = 0
        
        for col in range(n):
            for row in range(1, m):
                if grid[row][col] <= grid[row - 1][col]:
                    needed = grid[row - 1][col] + 1 - grid[row][col]
                    operations += needed
                    grid[row][col] += needed
        
        return operations
