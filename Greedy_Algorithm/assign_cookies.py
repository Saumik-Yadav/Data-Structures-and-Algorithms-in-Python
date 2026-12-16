"""Assume you are an awesome parent and want to give your children some cookies. But, you should give each child at most one cookie.
Each child i has a greed factor g[i], which is the minimum size of a cookie that the child will be content with; and each cookie j has
 a size s[j]. If s[j] >= g[i], we can assign the cookie j to the child i, and the child i will be content. Your goal is to maximize 
 the number of your content children and output the maximum number."""


"""Approach: first sort both the array greed and size of cookies, now start iterating through cookies size array and check if that 
cookie satisy the greed of 1st child if yes then move to next child and compare next cokie if not then that cookie can't satisfy
 the greed of any child so leave it and move it next"""


"""Time complexity: O(nlogn + mlogm) ---> for sorting both the array
    Space complexity: O(1)"""


class Solution:
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        left = 0
        cnt = 0
        for i in s:
            if (left < len(g)):
                if (i >= g[left]):
                    cnt += 1
                    left += 1
        return cnt