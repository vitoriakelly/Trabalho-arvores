class AVLNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 0


class AVL:
    def __init__(self):
        self.root = None
        self.rotations = 0
        self.max_height_observed = -1

    def insert(self, key):
        self.root = self._insert(self.root, key)
        self._update_max_height()

    def _insert(self, node, key):
        if node is None:
            return AVLNode(key)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        self._update_height(node)
        return self._balance(node)

    def remove(self, key):
        self.root = self._remove(self.root, key)
        self._update_max_height()

    def _remove(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._remove(node.left, key)
        elif key > node.key:
            node.right = self._remove(node.right, key)
        else:
            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            successor = self._min_node(node.right)
            node.key = successor.key
            node.right = self._remove(node.right, successor.key)

        self._update_height(node)
        return self._balance(node)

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

        return self._min_node(self.root).key

    def max(self):
        if self.root is None:
            return None

        current = self.root

        while current.right is not None:
            current = current.right

        return current.key

    def _min_node(self, node):
        current = node

        while current.left is not None:
            current = current.left

        return current

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1

        return node.height

    def _update_height(self, node):
        node.height = 1 + max(
            self._height(node.left),
            self._height(node.right)
        )

    def _balance_factor(self, node):
        if node is None:
            return 0

        return self._height(node.left) - self._height(node.right)

    def _balance(self, node):
        balance = self._balance_factor(node)

        # Caso esquerda-esquerda
        if balance > 1 and self._balance_factor(node.left) >= 0:
            return self._rotate_right(node)

        # Caso esquerda-direita
        if balance > 1 and self._balance_factor(node.left) < 0:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)

        # Caso direita-direita
        if balance < -1 and self._balance_factor(node.right) <= 0:
            return self._rotate_left(node)

        # Caso direita-esquerda
        if balance < -1 and self._balance_factor(node.right) > 0:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def _rotate_left(self, z):
        self.rotations += 1

        y = z.right
        temp = y.left

        y.left = z
        z.right = temp

        self._update_height(z)
        self._update_height(y)

        return y

    def _rotate_right(self, z):
        self.rotations += 1

        y = z.left
        temp = y.right

        y.right = z
        z.left = temp

        self._update_height(z)
        self._update_height(y)

        return y

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return

        self._inorder(node.left, result)
        result.append(node.key)
        self._inorder(node.right, result)

    def _update_max_height(self):
        current_height = self.height()

        if current_height > self.max_height_observed:
            self.max_height_observed = current_height