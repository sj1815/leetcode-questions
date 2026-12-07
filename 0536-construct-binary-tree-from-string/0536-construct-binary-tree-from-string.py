# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        if s == "":
            return None
        stack = []
        indx, vals, sign = 0, 0, 1
        cur = TreeNode()
        while indx < len(s):
            if s[indx] == '-':
                sign = -1
            elif s[indx].isdigit():
                cur.val = cur.val*10 + sign*int(s[indx])
            elif s[indx] == '(':
                stack.append(cur)
                cur = TreeNode()
                vals, sign = 0, 1
            elif s[indx] == ')':
                pre = stack.pop()
                if pre.left == None:
                    pre.left = cur
                else:
                    pre.right = cur
                cur = pre
            indx += 1
        return cur
        