"""Given the root of a binary tree, flatten the tree into a "linked list":
The "linked list" should use the same TreeNode class where the right child pointer points to the next node in the list
 and the left child pointer is always null.
The "linked list" should be in the same order as a pre-order traversal of the binary tree."""


"""Approach: this use morris method of solving in which we create 2 pointers lft and rit which points to left and right of
 root. move root.right to lft and then lft to the rightmost node then connect lft.right to rit and make root.left to Null, 
atlast move root to root.right"""


"""Time complexity: O(n)
    Space complexity: O(1)"""


class Solution:
    def flatten(self, root):
        while (root != None):
            lft = root.left
            rit = root.right
            if lft == None:
                root = root.right
            else:
                root.left = None
                root.right = lft
                while (lft.right):
                    lft = lft.right
                lft.right = rit
                root = root.right