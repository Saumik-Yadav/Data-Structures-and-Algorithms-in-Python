"""Given the root of a binary tree, return the top view of the binary tree.
The top view of a binary tree consists of the set of nodes visible when the tree is observed from above.
Return the values of these nodes ordered from the leftmost to the rightmost position.
If multiple nodes share the same horizontal distance from the root, only the node that appears first when traversing
 from left to right (i.e., the leftmost node) should be included in the result."""

"""Approach: take 1 queue for bfs storing the nodes and give root 0 distance and whenever go left decrease by 1 and 
when go right increase by 1. and create one dictionary in which store every first occurence of distance along with 
node data point and at last sort the dictionary values on the basis of keys and return the final array"""

"""Time complexity: O(n) + O(n) + O(nlogn) => O(nlogn)
    Space complexity: O(n) + O(n) + O(n) => O(n)"""

from collections import deque
class Solution:
    def topView(self, root):
        mapp = {}
        q = deque()
        if root is None:
            return []
        q.append((root,0))
        while q:
            size = len(q)
            for i in range(size):
                s = q.popleft()
                if (s[0].left):
                    q.append((s[0].left,s[1]-1))
                if (s[0].right):
                    q.append((s[0].right,s[1]+1))
                if s[1] not in mapp:
                    mapp[s[1]] = s[0].data
        lst = [mapp[i] for i in sorted(mapp)]
        return lst

"""in the bottom view replace this with this:
    if s[1] not in mapp:         ==>>        mapp[s[1]] = s[0].data
        mapp[s[1]] = s[0].data                                                    """