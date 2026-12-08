"""Given a binary tree, find the lowest common ancestor (LCA) of two given nodes in the tree.
According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes p and q as the lowest
 node in T that has both p and q as descendants (where we allow a node to be a descendant of itself)."""


"""Approach: use dfs here, first start from root check if it equal to p or q if yes then root will be your answer, then go to left 
and right subtree of root and check the same thing and store their result in left and right, now if 4 condtions will be there and 
you can see them in code"""

"""Time complexity: O(n)
    space complexity: O(h)"""


class Solution:
    def lowestCommonAncestor(self, root, p, q):
        def lca(root,p,q):
            if root is None:
                return None
            if (root is p or root is q):
                return root
            left = lca(root.left,p,q)
            right = lca(root.right,p,q)
            if (left and right):
                return root
            if left:
                return left
            return right
        return lca(root,p,q)