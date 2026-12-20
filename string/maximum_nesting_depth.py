"""A string s is a valid parentheses string (VPS) if it meets the following conditions:
It only contains digits 0-9, arithmetic operators +, -, *, /, and parentheses (, ).
The parentheses are balanced and correctly nested.
Your task is to compute the maximum nesting depth of parentheses in s. The nesting depth is the highest number of parentheses that 
are open at the same time at any point in the string."""


"""Approach: this is very simple just run a loop wheneven got '(' increase cnt by 1 and simult update maxi and if get ')' then reduce 
cnt by 1, and that's it . """


"""Time Complexity: O(n)
    Space complexity: O(1)"""


class Solution:
    def maxDepth(self, s: str) -> int:
        cnt = 0
        maxi = 0
        for i in s:
            if i == "(":
                cnt += 1
                maxi = max(maxi,cnt)
            elif i == ")":
                cnt -= 1
        return maxi