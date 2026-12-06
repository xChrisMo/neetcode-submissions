class Solution:
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> Optional[TreeNode]:
        pass
        # return node that comes immediately after p ? 
        # if p is last. return null
        # 

        # recursively check left and right, 
        # if any node == node, return node.right

        # using something similar to finding in a bst...
        curr = root
        successor = None
        
        while curr:    
            if not curr:
                return successor

            if curr.val > p.val:
                successor = curr
                curr = curr.left

            else:
                curr = curr.right

        return successor