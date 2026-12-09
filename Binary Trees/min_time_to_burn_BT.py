"""Given a target node data and a root of binary tree. If the target is set on fire, determine the shortest amount
 of time needed to burn the entire binary tree.
It is known that in 1 second all nodes connected to a given node get burned. That is its left child, right child, 
and parent."""


"""Approach: Same logic is applied as apply in all nodes distance at k but the difference is here target is value
 not a treenode so you have to make a pointer and point it to value during parent finding. and in the second BFS
   you have to reach till the end not just distance == k"""


"""Time Complexity: O(N) + O(N)
    Space Complexity: O(N) + O(N) + O(N)"""


from collections import deque
class Solution:
    def timeToBurnTree(self, root, start):
        if root is None:
            return 0
        if root.left == None and root.right == None:
            return 0
        q = deque()
        q.append(root)
        table = {}
        while q:
            s = q.popleft()
            if s.data == start:
                target = s
            if s.left:
                table[s.left] = s
                q.append(s.left)
            if s.right:
                table[s.right] = s
                q.append(s.right)
        visited = set()
        visited.add(target)
        time = 0
        q.append(target)
        while q:
            size = len(q)
            for i in range(size):
                s = q.popleft()
                if s in table:
                    if table[s] not in visited:
                        visited.add(table[s])
                        q.append(table[s])
                if s.left:
                    if s.left not in visited:
                        visited.add(s.left)
                        q.append(s.left)
                if s.right:
                    if s.right not in visited:
                        visited.add(s.right)
                        q.append(s.right)
            time += 1
        return time-1