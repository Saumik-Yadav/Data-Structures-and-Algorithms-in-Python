class Solution:
    def changeTree(self, root):

        def solve(node):
            if node is None:
                return

            if node.left is None and node.right is None:
                return

            child = 0

            if node.left:
                child += node.left.val

            if node.right:
                child += node.right.val

            if child >= node.val:
                node.val = child

            else:
                if node.left:
                    node.left.val = node.val
                elif node.right:
                    node.right.val = node.val

            solve(node.left)
            solve(node.right)

            total = 0

            if node.left:
                total += node.left.val

            if node.right:
                total += node.right.val

            node.val = total

        solve(root)