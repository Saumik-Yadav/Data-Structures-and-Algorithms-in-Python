"""Given the root of a binary tree, calculate the vertical order traversal of the binary tree.
For each node at position (row, col), its left and right children will be at positions (row + 1, col - 1) and (row + 1, 
col + 1) respectively. The root of the tree is at (0, 0).
The vertical order traversal of a binary tree is a list of top-to-bottom orderings for each column index starting from the
 leftmost column and ending on the rightmost column. There may be multiple nodes in the same row and same column. In such 
 a case, sort these nodes by their values.
Return the vertical order traversal of the binary tree."""

"""Approach: apply the level order traversal and store tuples in queue in the form of (node,row,col) and then store it in 
the list in the form of (col,row,value) then sort it and atlast print the level order traversal"""

"""Time complexity: O(n)
    Space complexity: O(h)"""

from collections import deque
class Solution:
    def verticalTraversal(self, root):
        if root is None:
            return []
        q = deque()
        q.append((root,0,0))
        ans = []
        while q:
            size = len(q)
            for i in range(size):
                node, row, col = q.popleft()
                if node.left:
                    q.append((node.left,row+1,col-1))
                if node.right:
                    q.append((node.right,row+1,col+1))
                ans.append((col,row,node.val))
        ans.sort()
        final = []
        prev = float(-inf)
        for col,row,node in ans:
            if col != prev:
                final.append([])
                prev = col
            final[-1].append(node)
        return final