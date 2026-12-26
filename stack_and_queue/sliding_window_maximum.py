"""You are given an array of integers nums, there is a sliding window of size k which is moving from the very left of the array to the very
 right. You can only see the k numbers in the window. Each time the sliding window moves right by one position.
Return the max sliding window."""


"""Approach: you need 2 data structure 1 deque for front and rear both side removal and a list for storing answer. first insert k elements 
directly into the deque if upcoming element is greater than stack top elemnts then pop from top until condition true and then append the 
upcoming element i the deque and also in every iteration remove 1 element from the bottom to maintain the size of window. and also append
 the deque bottom element int the list answer"""


"""Time complexity: O(2n) n for storing element in the deque and n for removing element from the deque from the either ends"""


from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        ava = deque()
        ans = []
        for i in range(len(nums)):
            if ava and ava[0] <= i-k:
                ava.popleft()
            while ava and nums[ava[-1]] <= nums[i]:
                ava.pop()
            ava.append(i)
            if i >= k-1:
                ans.append(nums[ava[0]])
        return ans