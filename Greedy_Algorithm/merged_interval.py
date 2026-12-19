"""Given an array of intervals where intervals[i] = [starti, endi], merge all overlapping intervals, and return an array of the
 non-overlapping intervals that cover all the intervals in the input."""


"""Apporach: first sort the array on the basis of start value, now if next interval start > prev end then everything is fine just
 add the interval in ans and update your start and end. but if it is not true then merged the loop until condition again satisfy
   and then add the final in answer"""


"""Time complexity: O(nlogn) + O(n)
    Space complexity: O(n) for storing the answer, O(1) auxillary space"""


class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key = lambda x:x[0])
        start= intervals[0][0]
        end = intervals[0][1]
        ans = []
        for i in range(1,len(intervals)):
            if intervals[i][0] <= end:
                start = min(start,intervals[i][0])
                end = max(end,intervals[i][1])
            else:
                ans.append([start,end])
                start = intervals[i][0]
                end  = intervals[i][1]
        ans.append([start,end])
        return ans