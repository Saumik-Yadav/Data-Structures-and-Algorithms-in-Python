"""Given an array of intervals intervals where intervals[i] = [starti, endi], return the minimum number of intervals you need to 
remove to make the rest of the intervals non-overlapping.
Note that intervals which only touch at a point are non-overlapping. For example, [1, 2] and [2, 3] are non-overlapping.
 """


"""Approach: first sort the array based on end value of interval and take first interval endtime as end, now start a loop and 
if next interval start >= end then it means that interval can stay so change end to this interval's end but if any interva don't
 satisfy this condition then increase count by one"""


"""Time complexity: O(n)+ O(nlogn)
    Space complexity: O(1)"""


class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        n = len(intervals)
        intervals.sort(key = lambda x: x[1])
        cnt = 0
        end_point = intervals[0][1]
        for i in range(1,n):
            if (end_point > intervals[i][0]):
                cnt += 1
            else:
                end_point = intervals[i][1]
        return cnt
