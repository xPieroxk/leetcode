# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root: return TreeNode(val)

        def dfs(curr):
            if not curr:
                return TreeNode(val)

            if val > curr.val:
                curr.right = dfs(curr.right)
            else:
                curr.left = dfs(curr.left)

            return curr

        return dfs(root)
