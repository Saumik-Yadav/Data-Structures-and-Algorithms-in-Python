"""Given a root of Binary Tree, perform the boundary traversal of the tree. 
The boundary traversal is the process of visiting the boundary nodes of the binary tree in the anticlockwise direction,
 starting from the root.
The boundary of a binary tree is the concatenation of the root, the left boundary, the leaves ordered from left-to-right,
 and the reverse order of the right boundary.
The left boundary is the set of nodes defined by the following:
The root node's left child is in the left boundary. If the root does not have a left child, then the left boundary is empty.
If a node in the left boundary and has a left child, then the left child is in the left boundary.
If a node is in the left boundary, has no left child, but has a right child, then the right child is in the left boundary.
The leftmost leaf is not in the left boundary.
The right boundary is similar to the left boundary, except it is the right side of the root's right subtree. Again, the
 leaf is not part of the right boundary, and the right boundary is empty if the root does not have a right child."""


"""Approach: make 4 different functions and join them first one is checking whether a node is leaf, 2nd one is print left
 boundary nodes excluding leaf nodes and 3rd is printing all leaf nodes from left to right, and 4th one is print right
   boundary from down to up"""

"""Time complexity: O(n) every functions takes O(n) time
    Space complexity: O(h) which is the DFS traversal space and also in 4th case a temp array is required and ans array
      to print final answer"""

class Solution:
    def boundary(self, root):
        ans = []
        def isleaf(root):
            return root.left == None and root.right == None
        def leftgo(root,ans):
            curr = root.left
            while curr:
                if not isleaf(curr):
                    ans.append(curr.data)
                if curr.left:
                    curr= curr.left
                else:
                    curr= curr.right
        def leaf(root,ans):
            if root is None:
                return 
            if isleaf(root):
                ans.append(root.data)
                return
            leaf(root.left,ans)
            leaf(root.right,ans)
        def rightgo(root,ans):
            curr = root.right
            temp = []
            while curr:
                if not isleaf(curr):
                    temp.append(curr.data)
                if (curr.right):
                    curr = curr.right
                else:
                    curr = curr.left
            temp.reverse()
            ans.extend(temp)
        if (root is None):
            return []
        if isleaf(root):
            return [root.data]
        else:
            ans.append(root.data)
        leftgo(root,ans)
        leaf(root,ans)
        rightgo(root,ans)
        return ans
