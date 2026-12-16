"""You are given the root of a binary search tree (BST), where the values of exactly two nodes of the tree were swapped by mistake.
 Recover the tree without changing its structure."""


"""Approach: create variables first, middle, last and prev and apply inorder traversal and find the position of both the incorrect
 position elements. now return back and check if last exist then swap values of last and first but if it doesn't exist then swap 
 values of first and middle."""


"""Time complexity: O(n)
    Space complexity: O(1) except recursion stack"""


class Solution:
    def recoverTree(self, root):
        def find(curr):
            nonlocal first,middle,last,prev
            if curr is None:
                return
            find(curr.left)
            if (prev != None):
                if (prev.val > curr.val):
                    if (first == None):
                        first = prev
                        middle = curr
                    else:
                        last = curr
            prev = curr
            find(curr.right)
        curr = root
        first= prev= middle= last = None
        find(curr)
        if last:
            first.val,last.val = last.val,first.val
        else:
            first.val,middle.val = middle.val,first.val