"""A valid parentheses string is either empty "", "(" + A + ")", or A + B, where A and B are valid parentheses strings, and + represents 
string concatenation.
For example, "", "()", "(())()", and "(()(()))" are all valid parentheses strings.
A valid parentheses string s is primitive if it is nonempty, and there does not exist a way to split it into s = A + B, with A and B 
nonempty valid parentheses strings.
Given a valid parentheses string s, consider its primitive decomposition: s = P1 + P2 + ... + Pk, where Pi are primitive valid parentheses
 strings.
Return s after removing the outermost parentheses of every primitive string in the primitive decomposition of s."""


"""Approach: since string is already valid, so start i =1 not 0, till end, if '(' comes then increase count by 1 and if ')' comes then
 decrease count by 1, and whenever cnt == 0 it means 1 primitive completed so appl string slicing and leave 1-1 bracket from both sides
   and concat to final string"""


"""Time complexity: O(n)
    Space complexity: O(n)"""


class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        final = ""
        i = 0
        cnt = 1
        for j in range(1,len(s)):
            if (s[j] == "("):
                cnt += 1
            else:
                cnt -= 1
                if ( cnt == 0):
                    final += s[i+1:j]
                    i = j + 1
        return final