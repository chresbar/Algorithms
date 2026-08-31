import random
from dijkstra import dijkstra
from binaryTree import *

if __name__ == '__main__':
    #arr = [random.randint(0, 9) for _ in range(10)]
    tree = BST()
    tree.insert_recursion(5)
    tree.insert_recursion(3)
    tree.insert_recursion(7)
    tree.insert_recursion(6)
    tree.insert_recursion(9)
    tree.remove_recursion(5)


