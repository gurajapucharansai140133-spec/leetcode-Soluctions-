class Solution:
    def constructFromPrePost(self, preorder: list[int], postorder: list[int]) -> 'TreeNode':
        if not preorder:
            return None
        
        root = TreeNode(preorder[0])
        
        if len(preorder) == 1:
            return root
        
        # preorder[1] is the root of the left subtree (if it exists)
        left_root_val = preorder[1]
        left_size = postorder.index(left_root_val) + 1
        
        # split preorder: [root] + [left subtree] + [right subtree]
        left_preorder = preorder[1 : 1 + left_size]
        right_preorder = preorder[1 + left_size :]
        
        # split postorder: [left subtree] + [right subtree] + [root]
        left_postorder = postorder[:left_size]
        right_postorder = postorder[left_size : -1]
        
        root.left = self.constructFromPrePost(left_preorder, left_postorder)
        root.right = self.constructFromPrePost(right_preorder, right_postorder)
        
        return root
