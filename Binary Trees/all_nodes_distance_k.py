"""Given the root of a binary tree, the value of a target node target, and an integer k, return an array of the values of all nodes that
 have a distance k from the target node.
You can return the answer in any order"""

"""Approach: use a queue and dictionary to store the parent element of every node except root. now take one visited set, previous  queue
 and a list ans, add elements in the queue as well as place it set and if distance == k then place all the elements in the ans list and 
 return it """


"""Time complexity: O(N) + O(N)
    Space complexity: O(N)+ O(N) + O(N)"""


from collections import deque
class Solution:
    def distanceK(self, root, target, k):
        table = {}
        if root is None:
            return []
        q = deque()
        q.append(root)
        while q:
            s = q.popleft()
            if s.left:
                q.append(s.left)
                table[s.left] = s 
            if s.right:
                q.append(s.right)
                table[s.right] = s
        visited = set()
        visited.add(target)
        q.append(target)
        distance = 0
        ans = []
        while q:
            size = len(q)
            if distance >= k:
                while q:
                    s = q.popleft()
                    ans.append(s.val)
                return ans
            for i in range(size):
                s = q.popleft()
                if s in table:
                    if table[s] not in visited:
                        q.append(table[s])
                        visited.add(table[s])
                if s.left:
                    if s.left not in visited:
                        q.append(s.left)
                        visited.add(s.left)
                if s.right:
                    if s.right not in visited:
                        q.append(s.right)
                        visited.add(s.right)
            distance += 1
        return ans