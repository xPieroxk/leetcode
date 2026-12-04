# BFS
from collections import deque
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        d = deque()
        if root:
            d.append(root)

        while d:
            size = len(d)
            for i in range(size):
                n = d.popleft()
                if i == size-1:
                    ans.append(n.val)
                if n.left:
                    d.append(n.left)
                if n.right:
                    d.append(n.right)
        return ans

# DFS
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        level = 0
        ans = []

        def dfs(node, curr_level):
            if not node: return
            nonlocal level
            if level == curr_level:
                level += 1
                ans.append(node.val)
            dfs(node.right, curr_level + 1)
            dfs(node.left, curr_level + 1)

        dfs(root, 0)

        return ans
