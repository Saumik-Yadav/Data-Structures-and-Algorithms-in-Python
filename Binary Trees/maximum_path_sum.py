"""
A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them.
 A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.
The path sum of a path is the sum of the node's values in the path.
Given the root of a binary tree, return the maximum path sum of any non-empty path."""

"""Approach: initialize max_sum with -inf and take nonlocal inside inner function. now calculate left sum and right sum
 individually and add them to find node sum. if a left sum or right node sum is negative then take 0 but not negative value."""

"""Time complexity: O(n)
    Space complexity: O(h)"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root):
        max_sum = float('-inf')
        def max_path(root):
            nonlocal max_sum 
            if (root is None):
                return 0
            max_left = max(0,max_path(root.left))
            max_right = max(0,max_path(root.right))
            max_sum = max(max_sum,root.val+max_left+max_right)
            return root.val + max(max_left,max_right)
        max_path(root)
        return max_sum