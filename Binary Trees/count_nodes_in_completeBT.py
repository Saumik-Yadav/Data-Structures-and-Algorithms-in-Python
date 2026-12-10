"""Given the root of a complete binary tree, return the number of the nodes in the tree.
According to Wikipedia, every level, except possibly the last, is completely filled in a complete binary tree, and all nodes
 in the last level are as far left as possible. It can have between 1 and 2h nodes inclusive at the last level h.
Design an algorithm that runs in less than O(n) time complexity."""


"""Approach: you have to check if orginal tree has lh and rh are equal if it is you can directly tell nodes = 2**lh - 1 ,
 but if it is not then divide the tree in its left and right subtree and apply same logic there and then add them using 1+
   lh + rh"""

"""Time complexity: O((logn)**2)
    Space Complexity: O(logn)"""


class Solution:
    def countNodes(self, root):
        if root is None:
            return 0
        lh = 1
        curr = root
        while (curr.left):
            lh += 1
            curr = curr.left
        rh = 1
        curr = root
        while (curr.right):
            rh += 1
            curr = curr.right
        if lh == rh:
            return 2**lh - 1
        lh = self.countNodes(root.left)
        rh = self.countNodes(root.right)
        return 1 + lh + rh