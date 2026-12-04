"""Given an integer array nums. Return the number of inversions in the array.
Two elements a[i] and a[j] form an inversion if a[i] > a[j] and i < j.
It indicates how close an array is to being sorted.
A sorted array has an inversion count of 0.
An array sorted in descending order has maximum inversion."""


"""Approach: you have to apply the concept of merge sort here and add cnt variable in it to count nums[i] > nums[j] """


"""Time complexity: O(nlogn)
   Space cimplexity: O(n)"""


class Solution:
    def numberOfInversions(self, nums):
        cnt = 0
        def merge(nums,start,end):
            cnt = 0
            if (start >= end):
                return cnt
            mid = start + (end-start)//2
            cnt += merge(nums,start,mid)
            cnt += merge(nums,mid+1,end)
            cnt += mergesort(nums,start,mid,end)
            return cnt
        def mergesort(nums,start,mid,end):
            temp1 = []
            cnt = 0
            i = start
            j = mid + 1
            while (i <=  mid and j <= end):
                if (nums[i] > nums[j]):
                    cnt += mid - i + 1
                    temp1.append(nums[j])
                    j += 1
                else:
                    temp1.append(nums[i])
                    i += 1
            while (i <= mid):
                temp1.append(nums[i])
                i += 1
            while (j <= end):
                temp1.append(nums[j])
                j += 1
            for k in range(len(temp1)):
                nums[start + k] = temp1[k]
            return cnt
        return merge(nums,0,len(nums)-1)