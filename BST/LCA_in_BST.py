"""Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes in the BST.
According to the definition of LCA on Wikipedia: “The lowest common ancestor is defined between two nodes p and q as the lowest 
node in T that has both p and q as descendants (where we allow a node to be a descendant of itself).”"""


"""Approach: if both p and q are on opposite side of node, then node will be LCA, if both are smaller than node then node = node.left
 and if both are larger then node then node = node.right"""


"""Time complexity: O(h)
    Space complexity: O(1)"""


class Solution:
    def lowestCommonAncestor(self, root, p, q):
        while root:
            if p == root or q == root:
                return root
            if (p.val < root.val and q.val > root.val) or (q.val < root.val and p.val > root.val):
                return root
            elif (p.val <root.val and q.val < root.val):
                root = root.left
            else:
                root = root.right