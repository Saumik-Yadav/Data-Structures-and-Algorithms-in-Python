"""Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] +
 nums[j] + nums[k] == 0.
Notice that the solution set must not contain duplicate triplets"""

"""Approach: first sort the list and create 3 pointers i,j and k. i points to 0, j to i+1 and k to n-1 in starting. use 2 loops
 and then check the condition if total<0 then move j to +1 or if total>0 then move k to -1 if total==0 then moves j and k until
   they reach the new value"""

"""Time Complexity: O(nlogn + n^2)
    Space Complexity: O(no. of triplets)"""


class Solution:
    def threeSum(self, nums):
        nums.sort()
        n = len(nums)
        ans = []
        for i in range(n):
            if (i>0 and nums[i] == nums[i-1]):
                continue
            j = i+1
            k = n-1
            while (j < k):
                total = nums[i] + nums[j] + nums[k]
                if (total == 0):
                    ans.append([nums[i],nums[j],nums[k]])
                    j += 1
                    k -= 1
                    while (j <k and nums[j] == nums[j-1]):
                        j += 1
                    while (j< k and nums[k] == nums[k+1]):
                        k -= 1
                elif (total < 0):
                    j += 1
                else:
                    k -= 1
        return ans