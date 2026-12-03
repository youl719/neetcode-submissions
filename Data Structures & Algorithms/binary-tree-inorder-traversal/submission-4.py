# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        cur = root
        Stack = []
        while cur or Stack:
            while cur:
                Stack.append(cur)
                cur = cur.left
            cur = Stack.pop()
            res.append(cur.val)
            cur = cur.right
        return res
