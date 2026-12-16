"""At a lemonade stand, each lemonade costs $5. Customers are standing in a queue to buy from you and order one at a time (in the order
 specified by bills). Each customer will only buy one lemonade and pay with either a $5, $10, or $20 bill. You must provide the correct
   change to each customer so that the net transaction is that the customer pays $5.
Note that you do not have any change in hand at first.
Given an integer array bills where bills[i] is the bill the ith customer pays, return true if you can provide every customer with the
 correct change, or false otherwise."""


"""Approach: if customer gives 5 then store it, if it gives 10 and if 5 notes are 0 then return False otherwise store it and if 
customer gives 20 then you can return 3 notes of 5 or 1 note of 10 and 1 note of 5 and if both the way is not possible then 
return False"""


"""Time complexity: O(n)
    space complexity: O(1)"""


class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        five = 0
        ten = 0
        for i in bills:
            if i == 5:
                five += 1
            elif i == 10:
                if five >= 1:
                    ten += 1
                    five -= 1
                else:
                    return False
            else:
                if five >= 1 and ten >= 1:
                    ten -= 1
                    five -= 1
                elif (five >= 3):
                    five -= 3
                else:
                    return False
        return True