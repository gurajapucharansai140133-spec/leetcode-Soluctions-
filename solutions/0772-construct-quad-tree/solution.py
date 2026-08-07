class Node:
    def __init__(self, val, isLeaf, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight

class Solution:
    def construct(self, grid: list[list[int]]) -> 'Node':
        def build(row, col, size):
            # check if this sub-grid is uniform
            first_val = grid[row][col]
            is_uniform = True
            
            for r in range(row, row + size):
                for c in range(col, col + size):
                    if grid[r][c] != first_val:
                        is_uniform = False
                        break
                if not is_uniform:
                    break
            
            if is_uniform:
                return Node(val=bool(first_val), isLeaf=True)
            
            half = size // 2
            top_left = build(row, col, half)
            top_right = build(row, col + half, half)
            bottom_left = build(row + half, col, half)
            bottom_right = build(row + half, col + half, half)
            
            return Node(val=True, isLeaf=False, 
                        topLeft=top_left, topRight=top_right,
                        bottomLeft=bottom_left, bottomRight=bottom_right)
        
        return build(0, 0, len(grid))
