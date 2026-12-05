"""Given an integer array nums, find a subarray that has the largest product, and return the product.
The test cases are generated so that the answer will fit in a 32-bit integer.
Note that the product of an array with a single element is the value of that element.
"""


"""Approach: we maintain 3 variables maximum, curr_max and curr_min for every iteration.. because a sudden negative number can change the
 whole game and make curr_min to the max value that's why storing it is very important and atlast of every iteration compare maximum and
 curr_max"""

"""Time complexity: O(n)
    Space complexity: O(1)"""

class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        if n == 0:
            return 0
        maximum = nums[0]
        curr_max = nums[0]
        curr_min = nums[0]
        for i in range(1,n):
            current = nums[i]
            prev_max = curr_max
            prev_min = curr_min

            curr_max = max(current,prev_max*current,prev_min*current)
            curr_min = min(current,prev_max*current,prev_min*current)

            maximum = max(maximum,curr_max)
        return maximum