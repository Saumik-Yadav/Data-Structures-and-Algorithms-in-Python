"""
Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is
 the inorder traversal of the same tree, construct and return the binary tree."""

"""Approach: the first element of preorder is the root and then find that value position in the inorder array using .index method.
 and then with the help of position find left and right pre and in order of root left and root right...."""

"""Time Complexity: O(n^2)   ---- .index() takes O(n) on every traversal
    Space Complexity: O(n)"""


class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder:
            return None
        root = TreeNode(preorder[0])
        mid = inorder.index(preorder[0])
        left_inorder = inorder[0:mid]
        right_inorder = inorder[mid+1:]
        left_preorder = preorder[1:mid+1]
        right_preorder = preorder[mid+1:]
        root.left = self.buildTree(left_preorder,left_inorder)
        root.right = self.buildTree(right_preorder,right_inorder)
        return root