"""Given a circular integer array nums (i.e., the next element of nums[nums.length - 1] is nums[0]), return the next greater number for every
 element in nums.
The next greater number of a number x is the first greater number to its traversing-order next in the array, which means you could search
 circularly to find its next greater number. If it doesn't exist, return -1 for this number."""


"""Approach: double the size of array make it 2 times, check using % operator. and most of the concepts are same as in next greater elements 01"""


"""Time complexity: O(4N)
    Space complexity: O(2N)"""


class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans = [-1]*n
        stk = []
        for i in range(2*n-1,-1,-1):
            while(stk and nums[i%n] >= stk[-1]):
                stk.pop()
            if (i < n):
                if (stk != []):
                    ans[i] = stk[-1]
            stk.append(nums[i%n])
        return ans