"""Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) of all the values of the
 nodes in the tree."""


"""Approach:  we can solve this question using inorder traversal, just we have to make sure we can properly return after finding
 required element"""


"""Time complexity: O(h+k)
    O(1) -- best case required element is head
    O(n) --- worst case 
    Space complexity: O(h)"""


class Solution:
    def kthSmallest(self, root, k):
        cnt = 0
        def inorder(root):
            nonlocal cnt
            if root is None:
                return
            left = inorder(root.left)
            if left is not None:
                return left
            cnt += 1
            if cnt == k:
                return root.val
            return inorder(root.right)
        return inorder(root)