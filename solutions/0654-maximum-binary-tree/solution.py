class Solution:
    def constructMaximumBinaryTree(self, nums: list[int]) -> 'TreeNode':
        stack = []
        
        for num in nums:
            node = TreeNode(num)
            last_popped = None
            
            # pop all smaller elements; the last one popped becomes this node's left child
            while stack and stack[-1].val < num:
                last_popped = stack.pop()
            
            node.left = last_popped
            
            # if stack isn't empty, this node becomes the right child of the new top
            if stack:
                stack[-1].right = node
            
            stack.append(node)
        
        # bottom of the stack is the root
        return stack[0]
        
