"""Serialization is the process of converting a data structure or object into a sequence of bits so that it can be stored in a file
 or memory buffer, or transmitted across a network connection link to be reconstructed later in the same or another computer environment.
Design an algorithm to serialize and deserialize a binary tree. There is no restriction on how your serialization/deserialization 
algorithm should work. You just need to ensure that a binary tree can be serialized to a string and this string can be deserialized
 to the original tree structure.
Clarification: The input/output format is the same as how LeetCode serializes a binary tree. You do not necessarily need to follow 
this format, so please be creative and come up with different approaches yourself."""


"""Approach: use queue for both the things and whenever None comes replace with # in serailize and whenever # comes replace with None
 in deserialize. I solve it using level order traversal. """

"""Time complexity: O(2n)
    Space complexity: O(2n)"""

from collections import deque
class Codec:

    def serialize(self, root):
        if root is None:
            return ""
        q = deque()
        q.append(root)
        ans = []
        while q:
            size = len(q)
            for i in range(size):
                s = q.popleft()
                if (s == "#"):
                    ans.append("#")
                    continue
                ans.append(str(s.val))
                if s.left:
                    q.append(s.left)
                else:
                    q.append("#")
                if s.right:
                    q.append(s.right)
                else:
                    q.append("#")
        return ",".join(ans)

    def deserialize(self, data):
        if data == "":
            return None
        ans = data.split(",")
        ans.reverse()
        root = TreeNode(int(ans.pop()))
        q = deque()
        q.append(root)
        while q:
            s = q.popleft()
            l = ans.pop()
            r = ans.pop()
            if (l == "#"):
                s.left = None
            else:
                left = TreeNode(int(l))
                q.append(left)
                s.left = left
            if (r == "#"):
                s.right = None
            else:
                right = TreeNode(int(r))
                q.append(right)
                s.right = right
        return root