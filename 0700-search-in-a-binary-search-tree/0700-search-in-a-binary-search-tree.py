# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        def search(root, val):
            if not root or root.val==val:
                return root
            if root.val>val:
                return search(root.left, val)
            return search(root.right, val)
        return search(root, val)