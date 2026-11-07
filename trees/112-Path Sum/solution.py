# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        def checkSum(root, current_sum):
            if not root:
                return False

            current_sum += root.val

            if not root.left and not root.right:
                return current_sum == targetSum

            return checkSum(root.left, current_sum) or checkSum(root.right, current_sum)
        
        return checkSum(root, 0)