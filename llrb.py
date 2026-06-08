RED = True
BLACK = False


class LLRBNode:
    def __init__(self, key, color=RED):
        self.key = key
        self.left = None
        self.right = None
        self.color = color


class LLRB:
    def __init__(self):
        self.root = None
        self.rotations = 0
        self.color_flips = 0
        self.max_height_observed = -1

    def is_red(self, node):
        if node is None:
            return False

        return node.color == RED

    def insert(self, key):
        self.root = self._insert(self.root, key)
        self.root.color = BLACK
        self._update_max_height()

    def _insert(self, node, key):
        if node is None:
            return LLRBNode(key, RED)

        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        else:
            return node

        if self.is_red(node.right) and not self.is_red(node.left):
            node = self.rotate_left(node)

        if self.is_red(node.left) and self.is_red(node.left.left):
            node = self.rotate_right(node)

        if self.is_red(node.left) and self.is_red(node.right):
            self.flip_colors(node)

        return node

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

    def remove(self, key):
        if not self.search(key):
            return

        if not self.is_red(self.root.left) and not self.is_red(self.root.right):
            self.root.color = RED

        self.root = self._remove(self.root, key)

        if self.root is not None:
            self.root.color = BLACK

        self._update_max_height()

    def _remove(self, node, key):
        if key < node.key:
            if node.left is not None:
                if not self.is_red(node.left) and not self.is_red(node.left.left):
                    node = self.move_red_left(node)

                node.left = self._remove(node.left, key)
        else:
            if self.is_red(node.left):
                node = self.rotate_right(node)

            if key == node.key and node.right is None:
                return None

            if node.right is not None:
                if not self.is_red(node.right) and not self.is_red(node.right.left):
                    node = self.move_red_right(node)

                if key == node.key:
                    successor = self._min_node(node.right)
                    node.key = successor.key
                    node.right = self.delete_min(node.right)
                else:
                    node.right = self._remove(node.right, key)

        return self.fix_up(node)

    def delete_min(self, node):
        if node.left is None:
            return None

        if not self.is_red(node.left) and not self.is_red(node.left.left):
            node = self.move_red_left(node)

        node.left = self.delete_min(node.left)

        return self.fix_up(node)

    def move_red_left(self, node):
        self.flip_colors(node)

        if self.is_red(node.right.left):
            node.right = self.rotate_right(node.right)
            node = self.rotate_left(node)
            self.flip_colors(node)

        return node

    def move_red_right(self, node):
        self.flip_colors(node)

        if self.is_red(node.left.left):
            node = self.rotate_right(node)
            self.flip_colors(node)

        return node

    def fix_up(self, node):
        if self.is_red(node.right):
            node = self.rotate_left(node)

        if self.is_red(node.left) and self.is_red(node.left.left):
            node = self.rotate_right(node)

        if self.is_red(node.left) and self.is_red(node.right):
            self.flip_colors(node)

        return node

    def rotate_left(self, node):
        self.rotations += 1

        x = node.right
        node.right = x.left
        x.left = node

        x.color = node.color
        node.color = RED

        return x

    def rotate_right(self, node):
        self.rotations += 1

        x = node.left
        node.left = x.right
        x.right = node

        x.color = node.color
        node.color = RED

        return x

    def flip_colors(self, node):
        self.color_flips += 1

        node.color = not node.color

        if node.left is not None:
            node.left.color = not node.left.color

        if node.right is not None:
            node.right.color = not node.right.color

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1

        return 1 + max(
            self._height(node.left),
            self._height(node.right)
        )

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