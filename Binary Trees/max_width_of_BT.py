"""Given the root of a binary tree, return the maximum width of the given tree.
The maximum width of a tree is the maximum width among all levels.
The width of one level is defined as the length between the end-nodes (the leftmost and rightmost non-null nodes),
 where the null nodes between the end-nodes that would be present in a complete binary tree extending down to that
   level are also counted into the length calculation.
It is guaranteed that the answer will in the range of a 32-bit signed integer."""


"""Approach:we will apply level order traversal, you have to give index value to each node of BT(start from 0) and on
 that basis you can calculate the width by lastnode - firstnode + 1. """


"""Time complexity: O(n)
    Space complexity: O(width of Bt) for storing (nodes,index) in deque"""

from collections import deque
class Solution:
    def widthOfBinaryTree(self, root):
        q = deque()
        q.append((root,0))
        width = 1
        while q:
            size = len(q)
            mini = q[0][1]
            first = 0
            last = 0
            for  i in range(size):
                s,ind = q.popleft()
                ind = ind - mini
                if i == 0:
                    first = ind
                if i == size-1:
                    last = ind
                if s.left:
                    q.append((s.left,2*ind))
                if s.right:
                    q.append((s.right,2*ind+1))
            width = max(width,last-first+1)
        return width