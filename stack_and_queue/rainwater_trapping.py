"""Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after
 raining."""


"""Approach: solve it using 2 pointers i and j which points either ends of list. i and j which has the minimum value moves inward and 
meanwhile update the lmax and rmax, and make sure that they contain the maximum value and leaves nothing. if current i or j is lesser
 than the its corresponding lmax or rmax then total += max value - current value"""


"""Time complexity: O(n)
    Space complexity: O(1)"""


class Solution:
    def trap(self, height: list[int]) -> int:
        i = 0
        j = len(height)-1
        lmax = 0
        rmax = 0
        total = 0
        while (i != j):
            if height[i] <= height[j]:
                if (height[i] < lmax):
                    total += lmax - height[i]
                lmax = max(lmax,height[i])
                i +=1
            else:
                if (height[j] < rmax):
                    total += rmax - height[j]
                rmax = max(rmax,height[j])
                j -= 1
        return total