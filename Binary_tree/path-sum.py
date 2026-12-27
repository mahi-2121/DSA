# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        def findSum(node,remaining):
            if node is None:
                return 0
            count=0
            if node.val==remaining:
                count+=1
            remaining-=node.val
            count+=findSum(node.left,remaining)
            count+=findSum(node.right,remaining)
            return count
        if root is None:
            return 0
        
        return( findSum(root,targetSum) + self.pathSum(root.left,targetSum) + self.pathSum(root.right,targetSum))
