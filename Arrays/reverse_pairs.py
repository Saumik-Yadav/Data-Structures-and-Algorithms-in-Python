"""Given an integer array nums, return the number of reverse pairs in the array.
A reverse pair is a pair (i, j) where:
0 <= i < j < nums.length and
nums[i] > 2 * nums[j]."""

"""Approach: apply merge sort algorithm here merge function recursively divide the nums array into halves and mergesort merge
 them in sorted order but before merging apply 2 pointers in both the array with the condition"""

"""Time complexity: O(nlogn)
    Space complexity: O(n)"""


class Solution:
    def reversePairs(self, nums):
        def mergesort(nums,start,mid,end):
            cnt = 0
            j = mid + 1
            for i in range(start,mid+1):
                while (j <=end and nums[i] > 2*nums[j]):
                    j += 1
                cnt += j - (mid+1)
            temp = []
            i = start
            j = mid + 1
            while (i<= mid and j <= end):
                if (nums[i] > nums[j]):
                    temp.append(nums[j])
                    j += 1
                else:
                    temp.append(nums[i])
                    i += 1
            while (i <= mid):
                temp.append(nums[i])
                i += 1
            while (j <= end):
                temp.append(nums[j])
                j += 1
            for i in range(len(temp)):
                nums[start + i] = temp[i]
            return cnt
        def merge(nums,start,end):
            cnt = 0
            if (start >= end):
                return cnt
            mid = start + (end-start)//2
            cnt += merge(nums,start,mid)
            cnt += merge(nums,mid+1,end)
            cnt += mergesort(nums,start,mid,end)
            return cnt
        return merge(nums,0,len(nums)-1)