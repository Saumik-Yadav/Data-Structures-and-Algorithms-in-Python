"""You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array
 represents your maximum jump length at that position.
Return true if you can reach the last index, or false otherwise."""


"""Approach: first check if there is any zero in the list, if there is no zero then your answer will always be correct.
 now u have to check if i > max_ind at any point it means there is no path to going forward and return false"""


"""Time complexity: O(n)
    Space complexity: O(1)"""


class Solution:
    def canJump(self, nums: list[int]) -> bool:
        if ( 0 not in nums):
            return True
        max_ind = 0
        for i in range(len(nums)):
            if (max_ind >= len(nums)):
                return True
            if (i > max_ind):
                return False
            max_ind = max(max_ind,i+nums[i])
        return True