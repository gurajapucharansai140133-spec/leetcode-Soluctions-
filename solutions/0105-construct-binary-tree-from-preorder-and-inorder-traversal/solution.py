# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import List, Optional

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) lookup
        inorder_index = {val: i for i, val in enumerate(inorder)}
        self.pre_idx = 0  # pointer into preorder, always points to next root to place
        
        def build(left: int, right: int) -> Optional[TreeNode]:
            # left, right are bounds (inclusive) into inorder for the current subtree
            if left > right:
                return None
            
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)
            
            mid = inorder_index[root_val]
            
            # Build left subtree first (preorder: root, left, right)
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            
            return root
        
        return build(0, len(inorder) - 1)
        
