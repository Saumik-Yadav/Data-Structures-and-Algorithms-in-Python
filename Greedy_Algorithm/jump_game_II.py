"""You are given a 0-indexed array of integers nums of length n. You are initially positioned at index 0.
Each element nums[i] represents the maximum length of a forward jump from index i. In other words, if you are at index i, you can
 jump to any index (i + j) where:
0 <= j <= nums[i] and
i + j < n
Return the minimum number of jumps to reach index n - 1. The test cases are generated such that you can reach index n - 1."""


"""Approach: this is very similar to valid parenthesis and solved by using range method, we create l and r. l points the lowest
 next step among all possible and r points to farthest step among all, and continue until r reaches end then whatever value stored 
 in digit will be our answer"""


"""Time complexity: O(n)
    space complexity: O(1)"""


class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        l = 0
        r = 0
        n = len(nums)
        while (r < n-1):
            farthest = 0
            for i in range(l,r+1):
                farthest = max(farthest,i+nums[i])
            l = r+1
            r = farthest
            jumps += 1
        return jumps