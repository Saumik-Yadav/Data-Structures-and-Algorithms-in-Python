"""Implement the BSTIterator class that represents an iterator over the in-order traversal of a binary search tree (BST):
BSTIterator(TreeNode root) Initializes an object of the BSTIterator class. The root of the BST is given as part of the constructor.
 The pointer should be initialized to a non-existent number smaller than any element in the BST.
boolean hasNext() Returns true if there exists a number in the traversal to the right of the pointer, otherwise returns false.
int next() Moves the pointer to the right, then returns the number at the pointer.
Notice that by initializing the pointer to a non-existent smallest number, the first call to next() will return the smallest element
 in the BST.
You may assume that next() calls will always be valid. That is, there will be at least a next number in the in-order traversal when 
next() is called."""


"""Approach: init will only contain the st which stores left part of the node and a function allLeft which actually put all the left
 elements in the stack, next function print the element which is the top and if right child exist then it will send it to the allLeft
   function, and hasnext returns true if there is any element in the stack"""


"""Time complexity: O(1) on average
    Space complexity: O(h)"""


class BSTIterator:

    def __init__(self, root):
        self.st = []
        self.allLeft(root)

    def allLeft(self,root):
        while root:
            self.st.append(root)
            root = root.left

    def next(self) -> int:
        top = self.st.pop()
        if top.right:
            self.allLeft(top.right)
        return top.val

    def hasNext(self) -> bool:
        return self.st != []