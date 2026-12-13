"""Given the root of a binary tree, determine if it is a valid binary search tree (BST).
A valid BST is defined as follows:
The left subtree of a node contains only nodes with keys strictly less than the node's key.
The right subtree of a node contains only nodes with keys strictly greater than the node's key.
Both the left and right subtrees must also be binary search trees."""


"""Approach: when the root is entered there is no condition on it it can have any value, but as soon as we traverse its
 children we continuously applying more and more conditions on it make make the range small..."""


"""Time complexity: O(n)
    Space complexity: O(h)"""


class Solution:
    def isValidBST(self, root):
        def check(root,low,high):
            if root == None:
                return True
            if root.val <= low or root.val >= high:
                return False
            return check(root.left,low,root.val) and check(root.right,root.val,high)
        return check(root,float("-inf"),float("inf"))