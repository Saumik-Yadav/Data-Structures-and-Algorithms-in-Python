"""Given a roman numeral, convert it to an integer."""


"""Approach: keep track of previous element, if previous element is greater than current then simple add the current element in ans 
but if it is not then subtract 2 times of previous element from the current element and then add it in the ans"""


"""Time complexity: O(n)
    Space complexity: O(7) = O(1)"""


class Solution:
    def romanToInt(self, s: str) -> int:
        D = {"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        total = 0
        prev = 0
        for i in s:
            if (prev < D[i]):
                total += D[i] - 2*prev
            else:
                total += D[i]
            prev = D[i]
        return total