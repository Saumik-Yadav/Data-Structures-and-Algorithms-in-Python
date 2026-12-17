"""You have n items; the i-th item has value val[i] and weight wt[i].
A knapsack can carry at most capacity units of weight.
You may take any fraction of an item (i.e. split items).
Return the maximum total value that can be placed in the knapsack, rounded to exactly 6 decimal places."""


"""Approach: first create a Data sturcture list and store ratio of profit/weight, profit and weight of individual items in the form of list of tuples,
 then sort the list on the basis of ratio in the descending order... now select those sacks directly until it is gerater than capacity and then atlast
   select the fractional part"""


"""Time complexity: O(nlogn)
    Space complexity: O(n)"""


class Solution:
    def fractionalKnapsack(self, val, wt, cap):
        items = []
        for i in range(len(val)):
            ratio = val[i]/wt[i]
            items.append((ratio,val[i],wt[i]))
        items.sort(reverse = True)
        total = 0.0
        for ratio,value,weight in items:
            if (cap > weight):
                total += value
                cap -= weight
            else:
                total += ratio*cap
                break
        return round(total,6)