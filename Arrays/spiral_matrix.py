"""Given an m x n matrix, return all elements of the matrix in spiral order.
"""

"""Approach: assign left,right,top and bottom and run 4 loops for each side and decrease or increase pointers by 1 as needed
 and apply while conditions for termination"""


"""Time Complexity: O(n)
    Space Complexity: O(n)"""


class Solution:
    def spiralOrder(self, matrix):
        n = len(matrix)
        m = len(matrix[0])
        ans = []
        top = 0
        bottom = n-1
        left = 0
        right = m-1
        while (top <= bottom and left <= right):
            for i in range(left,right+1):
                ans.append(matrix[top][i])
            top += 1
            for i in range(top,bottom+1):
                ans.append(matrix[i][right])
            right -= 1
            if (left<= right):
                for i in range(right,left-1,-1):
                    ans.append(matrix[bottom][i])
                bottom -= 1
            if (top <= bottom):
                for i in range(bottom,top-1,-1):
                    ans.append(matrix[i][left])
                left += 1
        return ans