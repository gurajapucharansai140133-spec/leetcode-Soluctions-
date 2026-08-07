class Node:
    def __init__(self, val, isLeaf, topLeft=None, topRight=None, bottomLeft=None, bottomRight=None):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight

class Solution:
    def intersect(self, quadTree1: 'Node', quadTree2: 'Node') -> 'Node':
        # Case 1: either is a leaf with val=True -> result is all True
        if quadTree1.isLeaf:
            if quadTree1.val:
                return Node(True, True)
            else:
                return quadTree2
        
        if quadTree2.isLeaf:
            if quadTree2.val:
                return Node(True, True)
            else:
                return quadTree1
        
        # Both are internal nodes -> recurse on children
        top_left = self.intersect(quadTree1.topLeft, quadTree2.topLeft)
        top_right = self.intersect(quadTree1.topRight, quadTree2.topRight)
        bottom_left = self.intersect(quadTree1.bottomLeft, quadTree2.bottomLeft)
        bottom_right = self.intersect(quadTree1.bottomRight, quadTree2.bottomRight)
        
        # Try to collapse if all four children are identical leaves
        if (top_left.isLeaf and top_right.isLeaf and 
            bottom_left.isLeaf and bottom_right.isLeaf and
            top_left.val == top_right.val == bottom_left.val == bottom_right.val):
            return Node(top_left.val, True)
        
        return Node(True, False, top_left, top_right, bottom_left, bottom_right)
