# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def balanceBST(self, root: TreeNode) -> TreeNode:
        # Step 1: In-order traversal to get sorted node values
        def inorder(node, res):
            if not node:
                return
            inorder(node.left, res)
            res.append(node.val)
            inorder(node.right, res)
        
        sorted_vals = []
        inorder(root, sorted_vals)
        
        # Step 2: Build a balanced BST from the sorted array
        def build(vals, lo, hi):
            if lo > hi:
                return None
            mid = (lo + hi) // 2
            node = TreeNode(vals[mid])
            node.left = build(vals, lo, mid - 1)
            node.right = build(vals, mid + 1, hi)
            return node
        
        return build(sorted_vals, 0, len(sorted_vals) - 1)
        
