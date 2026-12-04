"""Given an integer array nums of size n containing values from [1, n] and each value appears exactly once in the array,
 except for A, which appears twice and B which is missing.
Return the values A and B, as an array of size 2, where A appears in the 0-th index and B in the 1st index.
Note: You are not allowed to modify the original array."""

"""Approach: this is pure mathematics solution find sum and square of sum of number from 1 to n using formulas and subtract
 them with the actual sum and square od sum by calculating through loop and then solve linear equations in 2 variables."""


"""Time complexity: O(n)
    Space complexity: O(1)"""

class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        Sum = n *(n+1)//2
        Squ = n*(n+1)*(2*n+1)//6
        s1 = 0
        s2 = 0
        for i in nums:
            s1 += i
            s2 += i*i
        val1 = Sum - s1
        val2 = (Squ - s2)//val1
        miss = (val1 + val2)//2
        repe = miss - val1
        return [repe,miss]