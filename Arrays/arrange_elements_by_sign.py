"""You are given a 0-indexed integer array nums of even length consisting of an equal number of positive and negative integers.
You should return the array of nums such that the array follows the given conditions:
Every consecutive pair of integers have opposite signs.
For all integers with the same sign, the order in which they were present in nums is preserved.
The rearranged array begins with a positive integer.
Return the modified array after rearranging the elements to satisfy the aforementioned conditions."""


"""Approach: create an array and assign all n elements to 0, now make 2 pointer i and j. i points to positive numbers and j
 points to odd numbers, run a for loop and place elemnets in the final array by increase pointers by 2"""


"""Time complexity: O(n) 
    Space complexity: O(1) only required array to print answer"""

class Solution:
    def rearrangeArray(self, nums):
        n = len(nums)
        ans = [0] * n

        i = 0
        j = 1

        for num in nums:
            if num > 0:
                ans[i] = num
                i += 2
            else:
                ans[j] = num
                j += 2

        return ans
