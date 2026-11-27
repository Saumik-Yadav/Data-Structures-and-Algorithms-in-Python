"""Given the root of a binary tree, check whether it is a mirror of itself (i.e., symmetric around its center)."""

"""Approach: this is similar to balanced binary tree but here mirror is asked so we compare left->left with right->right
 and left->right with right->left"""

"""Time compexity: O(n)
    Space complexity: O(h) which is O(n) in worst case"""

class Solution:
    def isSymmetric(self, root):
        p = root.left
        q = root.right
        def symm(p,q):
            if (p== None or q == None):
                return p == q
            return (p.val == q.val and symm(p.left,q.right) and symm(p.right,q.left))
        return symm(p,q)