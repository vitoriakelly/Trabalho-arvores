from collections import deque


class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.rotations = 0
        self.max_height_observed = -1

    def insert(self, key):
        if self.root is None:
            self.root = BSTNode(key)
            return

        current = self.root

        while True:
            if key < current.key:
                if current.left is None:
                    current.left = BSTNode(key)
                    return
                current = current.left

            elif key > current.key:
                if current.right is None:
                    current.right = BSTNode(key)
                    return
                current = current.right

            else:
                return

    def search(self, key):
        current = self.root

        while current is not None:
            if key == current.key:
                return True

            if key < current.key:
                current = current.left
            else:
                current = current.right

        return False

    def min(self):
        if self.root is None:
            return None

        current = self.root

        while current.left is not None:
            current = current.left

        return current.key

    def max(self):
        if self.root is None:
            return None

        current = self.root

        while current.right is not None:
            current = current.right

        return current.key

    def remove(self, key):
        parent = None
        current = self.root

        while current is not None and current.key != key:
            parent = current

            if key < current.key:
                current = current.left
            else:
                current = current.right

        if current is None:
            return

        if current.left is not None and current.right is not None:
            successor_parent = current
            successor = current.right

            while successor.left is not None:
                successor_parent = successor
                successor = successor.left

            current.key = successor.key

            parent = successor_parent
            current = successor

        child = current.left if current.left is not None else current.right

        if parent is None:
            self.root = child
        elif parent.left == current:
            parent.left = child
        else:
            parent.right = child

    def inorder(self):
        result = []
        stack = []
        current = self.root

        while stack or current is not None:
            while current is not None:
                stack.append(current)
                current = current.left

            current = stack.pop()
            result.append(current.key)
            current = current.right

        return result

    def height(self):
        if self.root is None:
            return -1

        queue = deque([(self.root, 0)])
        max_height = 0

        while queue:
            node, level = queue.popleft()
            max_height = max(max_height, level)

            if node.left is not None:
                queue.append((node.left, level + 1))

            if node.right is not None:
                queue.append((node.right, level + 1))

        return max_height