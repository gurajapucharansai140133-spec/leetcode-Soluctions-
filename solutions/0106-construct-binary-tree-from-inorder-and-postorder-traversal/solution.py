# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import List, Optional

class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) lookup
        inorder_index = {val: i for i, val in enumerate(inorder)}
        self.post_idx = len(postorder) - 1  # pointer into postorder, points to next root
        
        def build(left: int, right: int) -> Optional[TreeNode]:
            # left, right are bounds (inclusive) into inorder for the current subtree
            if left > right:
                return None
            
            root_val = postorder[self.post_idx]
            self.post_idx -= 1
            root = TreeNode(root_val)
            
            mid = inorder_index[root_val]
            
            # Build right subtree first (postorder: left, right, root — 
            # so processing from the back means we hit right subtree's root before left's)
            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)
            
            return root
        
        return build(0, len(inorder) - 1)
