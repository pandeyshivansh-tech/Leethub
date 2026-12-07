# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        suma = 0
        def sum(root, low, high):
            nonlocal suma
            if not root:
                return
            if root.val in range(low, high+1):
                suma += root.val
            sum(root.left, low, high)
            sum(root.right, low, high)
        sum(root, low, high)
        return suma