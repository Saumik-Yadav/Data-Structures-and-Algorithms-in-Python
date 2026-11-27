"""Given the root of a binary tree, return the length of the diameter of the tree.

The diameter of a binary tree is the length of the longest path between any two nodes in a tree. This path may or may not pass through
 the root.

The length of a path between two nodes is represented by the number of edges between them."""

"""Approach: first write the code of height of tree and calculate the diameter is the maximum of lh + rh and diameter and make
 diameter nonlocal variable inside height so that wheneven you update the value of diameter inside height function its value also
   get upgrade in original function and at last you can return it"""

"""Time complexity: O(n)
    Space complexity: O(n)"""

class Solution:
    def diameterOfBinaryTree(self, root):
        diameter = 0
        def height(node):
            nonlocal diameter
            if node is None:
                return 0
            lh = height(node.left)
            rh = height(node.right)
            diameter = max(diameter,lh+rh)
            return 1 + max(lh,rh)
        height(root)
        return diameter