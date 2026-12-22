"""The beauty of a string is the difference in frequencies between the most frequent and least frequent characters.
For example, the beauty of "abaacc" is 3 - 1 = 2.
Given a string s, return the sum of beauty of all of its substrings."""


"""Approach: create a array of 26 size with 0 and in the loop whenever got a alphabet add its count to it and in every iteration ,
 calculate max_f and min_f """


"""Time complexity: O(n**2)
    space complexity: O(1)"""


class Solution:
    def beautySum(self, s: str) -> int:
        beauty = 0
        n = len(s)
        for i in range(n):
            freq = [0]*26
            for j in range(i,n):
                freq[ord(s[j]) - ord('a')] += 1
                max_f = 0
                min_f = j-i+1
                for f in freq:
                    if f >0:
                        max_f = max(max_f,f)
                        min_f = min(min_f,f)
                beauty += max_f - min_f
        return beauty