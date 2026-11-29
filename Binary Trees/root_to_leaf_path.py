"""Given the root of a binary tree. Return all the root-to-leaf paths in the binary tree.
A leaf node of a binary tree is the node which does not have a left and right child."""

"""Approach: we will use backtracking here and always save a copy of temp in ans so that changes in temp won't reflect in 
ans. we will use 2 pop function the first one will pop the leaf node after inserting into temp and second pop will remove
 the non leaf node if it's complete subtree is done"""

"""Time complexity: O(n)
    Space complexity: O(h) worst case O(n)"""


class Solution:
    def allRootToLeaf(self, root):
        ans = []
        def rootleaf(root,temp):
            if root is None:
                return
            temp.append(root.data)
            if (root.left == None and root.right == None):
                ans.append(temp.copy())
                temp.pop()
                return 
            rootleaf(root.left,temp)
            rootleaf(root.right,temp)
            temp.pop()
        rootleaf(root,[])
        return ans 