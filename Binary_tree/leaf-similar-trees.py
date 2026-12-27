class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        def findLeafs(root,leave):
            if root is None:
                return
            if root.left is None and root.right is None:
                leave.append(root.val)
                return
            findLeafs(root.left,leave)
            findLeafs(root.right,leave)
        leave1=[]
        leave2=[]
        findLeafs(root1,leave1)
        findLeafs(root2,leave2)
        return leave1==leave2
