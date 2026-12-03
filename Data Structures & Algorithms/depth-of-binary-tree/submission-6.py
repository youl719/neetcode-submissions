# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        Stack = [[root,1]]
        res = 0
        while Stack:
            node, depth = Stack.pop()
            if node:
                res = max(res,depth)
                Stack.append([node.left,depth+1])
                Stack.append([node.right,depth+1])
        
        return res