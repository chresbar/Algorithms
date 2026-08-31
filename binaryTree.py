from collections import deque
from importlib.resources.abc import TraversableResources
from typing import List


class TreeNode:
    def __init__(self, value: int):
        self.val = value
        self.left = None
        self.right = None

class BT:
    def __init__(self):
        self.root = None

    def insert_recursion(self, value: int):
        def insert(node: TreeNode):
            if not node:
                return TreeNode(value)
            # checking order matters, first left then right, then we are going deeper left
            if not node.left:
                node.left = insert(node.left)
            elif not node.right:
                node.right = insert(node.right)
            else:
                node.left = insert(node.left)
            return node
        self.root = insert(self.root)

    def insert_iterative(self, value: int):
        if not self.root:
            self.root = TreeNode(value)
            return

        queue = deque([self.root])
        while queue:
            node = queue.popleft()
            if not node.left:
                node.left = TreeNode(value)
                return
            else:
                queue.append(node.left)

            if not node.right:
                node.right = TreeNode(value)
                return
            else:
                queue.append(node.right)

class BST:
    def __init__(self):
        self.root = None

    def insert_recursion(self, value: int):
        def insert(node: TreeNode, value: int):
            if not node:
                return TreeNode(value)
            if value < node.val:
                node.left = insert(node.left, value)
            else:
                node.right = insert(node.right, value)
            return node
        self.root = insert(self.root, value)

    def insert_iterative(self, value: int):
        if not self.root:
            self.root = TreeNode(value)
            return

        current = self.root
        while current:
            if value < current.val:
                if not current.left:
                    current.left = TreeNode(value)
                    return
                current = current.left
            else:
                if not current.right:
                    current.right = TreeNode(value)
                    return
                current = current.right

    # left -> root -> right
    def inorder_recursion(self) -> List[int]:
        def inorder(node: TreeNode):
            if not node:
                return []
            result = []
            result += inorder(node.left)
            result.append(node.val)
            result += inorder(node.right)
            return result
        return inorder(self.root)

    def inorder_iterative(self) -> List[int]:
        result = []
        stack = []
        current = self.root
        while stack and current:
            while current:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.val)
            current = current.left
        return result

    # root -> left -> right
    def preorder_recursion(self) -> List[int]:
        def preorder(node: TreeNode):
            if not node:
                return []
            result = [node.val]
            result += preorder(node.left)
            result += preorder(node.right)
            return result
        return preorder(self.root)

    def preorder_iterative(self) -> List[int]:
        result = []
        if not self.root:
            return result
        stack = [self.root]
        while stack:
            current = stack.pop()
            result.append(current.val)
            if current.right:
                stack.append(current.right)
            if current.left:
                stack.append(current.left)
        return result

    # left -> right -> root
    def postorder_recursion(self) -> List[int]:
        def postorder(node: TreeNode):
            if not node:
                return []
            result = []
            result += postorder(node.left)
            result += postorder(node.right)
            result.append(node.val)
            return result
        return postorder(self.root)

    def postorder_iterative(self) -> List[int]:
        result = []
        if not self.root:
            return result
        stack = [self.root]
        while stack:
            current = stack.pop()
            result.append(current.val)
            if current.left:
                stack.append(current.left)
            if current.right:
                stack.append(current.right)
        return result[::-1]

    def find_recursion(self, value: int) -> bool:
        def find(node: TreeNode, value: int) -> bool:
            if not node:
                return False
            if node.val == value:
                return True
            if value < node.val:
                return find(node.left, value)
            else:
                return find(node.right, value)
        return find(self.root, value)

    def find_iterative(self, value: int) -> bool:
        current = self.root
        while current:
            if current.val == value:
                return True
            if current.val < value:
                current = current.left
            else:
                current = current.right
        return False

    def remove_recursion(self, value: int):
        def remove(node: TreeNode, value: int) -> TreeNode:
            if not node:
                return None
            if value < node.val:
                node.left = remove(node.left, value)
            elif value > node.val:
                node.right = remove(node.right, value)
            else:
                if not node.left:
                    return node.right
                elif not node.right:
                    return node.left

                successor = node.right
                while successor.left:
                    successor = successor.left
                node.val = successor.val
                node.right = remove(node.right, successor.val)
        self.root = remove(self.root, value)

    def height_recursion(self) -> int:
        def height(node: TreeNode) -> int:
            if not node:
                return -1
            return 1 + max(height(node.left), height(node.right))
        return height(self.root)

    def height_iterative(self) -> int:
        if not self.root:
            return 0
        queue = deque([self.root])
        height = 0
        while queue:
            size = len(queue)
            for _ in range(size):
                current = queue.popleft()
                if current.left:
                    queue.append(current.left)
                else:
                    queue.append(current.right)
            height += 1
        return height


    def balanced_recursion(self):
        def balanced(node: TreeNode) -> int:
            if not node:
                return 0

            left = balanced(node.left)
            if left == -1:
                return -1

            right = balanced(node.right)
            if right == -1:
                return -1

            if abs(left - right) > 1:
                return -1

            return max(left, right) + 1
        return balanced(self.root) != -1

    # def balanced_iterative(self):
    #     if not self.root:
    #         return True
    #
    #     stack = []
    #     current = self.root
    #
    #     while stack or current:
    #         if current:
    #             stack.append(current)
    #             current = current.left
    #         else:
    #
    #
    #     return True
