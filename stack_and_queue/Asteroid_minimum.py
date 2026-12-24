"""We are given an array asteroids of integers representing asteroids in a row. The indices of the asteroid in the array represent their
 relative position in space.
For each asteroid, the absolute value represents its size, and the sign represents its direction (positive meaning right, negative meaning
 left). Each asteroid moves at the same speed.
Find out the state of the asteroids after all collisions. If two asteroids meet, the smaller one will explode. If both are the same size,
 both will explode. Two asteroids moving in the same direction will never meet."""


"""Approach: there is only one case of collision when left is positive and right is negative, so we have to handle it properly bu checking their 
magnitude and all the others cases directly append in the answer"""


"""Time complexity: O(N)
    Space complexity: O(N)"""


class Solution:
    def asteroidCollision(self, asteroids):
        ans = []
        stk = []
        for i in asteroids:
            if i < 0:
                if stk == []:
                    ans.append(i)
                else:
                    while stk and stk[-1] < abs(i):
                        stk.pop()
                    if stk == []:
                        ans.append(i)
                    elif stk[-1] == abs(i):
                        stk.pop()
            else:
                stk.append(i)
        for i in stk:
            ans.append(i)
        return ans