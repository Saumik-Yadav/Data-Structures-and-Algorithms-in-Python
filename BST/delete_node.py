"""Given a root node reference of a BST and a key, delete the node with the given key in the BST. Return the root node reference
 (possibly updated) of the BST.
Basically, the deletion can be divided into two stages:
Search for a node to remove.
If the node is found, delete the node."""


"""Approach: first we have to reach the key element then, we key is not present then return root, if atmost 1 child is present then
 return directly that child and if 2 children are present"""

"""Time complexity: O(h)
    Space complexity: O(1)"""


class Solution:
    def deleteNode(self, root, key):
        if root is None:
            return None
        curr = root
        prev = None
        while curr and curr.val != key:
            prev = curr
            if key < curr.val:
                curr = curr.left
            else:
                curr = curr.right
        if curr is None:
            return root
        if curr.left is None:
            child = curr.right
        elif curr.right is None:
            child = curr.left
        else:
            predecessor = curr.left
            while predecessor.right:
                predecessor = predecessor.right
            predecessor.right = curr.right
            child = curr.left
        if prev is None:
            return child
        if prev.left == curr:
            prev.left = child
        else:
            prev.right = child
        return root