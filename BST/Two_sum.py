"""Given the root of a binary search tree and an integer k, return true if there exist two elements in the BST such that their sum
 is equal to k, or false otherwise."""


"""Approach: this is very similar to normal 2 sum problem, we find target - element and see if it already present in set if it is
 then return true otherwise recursively search in left and right subtree and if at the end it is not found in set then return false"""


"""Time complexity: O(n)
    Space complexity: O(n)"""


class Solution:
    def findTarget(self, root, k):
        def twoSum(root,k,seen):
            if root is None:
                return False
            complement = k - root.val
            if complement in seen:
                return True
            seen.add(root.val)
            return (twoSum(root.left,k,seen) or twoSum(root.right,k,seen))
        seen = set()
        return twoSum(root,k,seen)