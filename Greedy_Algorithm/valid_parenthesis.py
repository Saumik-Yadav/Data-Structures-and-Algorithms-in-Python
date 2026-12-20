"""Given a string s containing only three types of characters: '(', ')' and '*', return true if s is valid.
The following rules define a valid string:
Any left parenthesis '(' must have a corresponding right parenthesis ')'.
Any right parenthesis ')' must have a corresponding left parenthesis '('.
Left parenthesis '(' must go before the corresponding right parenthesis ')'.
'*' could be treated as a single right parenthesis ')' or a single left parenthesis '(' or an empty string "".
 """


"""Approach: this question is solved by range method, if '(' is present then we increase both low and high by 1, if ')' 
comes then decrease both by 1 but '*' comes then decrease low by 1 and increase high by 1, bec both of them represent
 the range of our answer. if high <0 then return False directly. and if final low == 0 then only answer is correct"""


"""Time complexity: O(n)
    Space complexity: O(1)"""


class Solution:
    def checkValidString(self, s: str) -> bool:
        low = 0
        high = 0
        for i in range(len(s)):
            if (s[i] == "("):
                low += 1
                high += 1
            elif (s[i] == ")"):
                low -= 1
                high -= 1
            else:
                low -= 1
                high += 1
            if (low < 0):
                low = 0
            if (high < 0):
                return False
        return low == 0