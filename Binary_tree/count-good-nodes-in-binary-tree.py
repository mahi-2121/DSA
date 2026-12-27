class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def df(node,max_val):
            if node is None:
                return 0
            count=0 
            if node.val>=max_val:
                count+=1

            max_val=max(max_val,node.val)
            count += df(node.left, max_val)
            count += df(node.right, max_val)
            return count
        return df(root,root.val) 
        
