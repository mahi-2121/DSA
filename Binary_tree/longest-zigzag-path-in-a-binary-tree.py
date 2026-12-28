# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        result=0
        def df(node,direction,length):
            nonlocal result
            if node is None:
                return
            result= max(result,length)
            if direction=="left":
                if node.left:
                    df(node.left,"right",length +1)
                if node.right:
                    df(node.right,"left",1)
            else:
                if node.right:
                    df(node.right,"left",length+1)
                if node.left:
                    df(node.left,"right",1)
        df(root,"left",0)
        df(root,"right",0)
        return result
