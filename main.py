from bst import BST
from avl import AVL
from llrb import LLRB


def test_bst():
    print("\n=== TESTE BST ===")

    tree = BST()
    values = [50, 30, 70, 20, 40, 60, 80]

    for v in values:
        tree.insert(v)

    print("Em ordem:", tree.inorder())
    print("Min:", tree.min())
    print("Max:", tree.max())
    print("Altura:", tree.height())
    print("Busca 40:", tree.search(40))
    print("Busca 100:", tree.search(100))

    tree.remove(50)

    print("Apos remover 50:")
    print("Em ordem:", tree.inorder())
    print("Altura:", tree.height())


def test_avl():
    print("\n=== TESTE AVL ===")

    tree = AVL()
    values = [10, 20, 30, 40, 50, 25]

    for v in values:
        tree.insert(v)

    print("Em ordem:", tree.inorder())
    print("Min:", tree.min())
    print("Max:", tree.max())
    print("Altura:", tree.height())
    print("Maior altura observada:", tree.max_height_observed)
    print("Rotacoes:", tree.rotations)
    print("Busca 25:", tree.search(25))
    print("Busca 100:", tree.search(100))

    tree.remove(40)

    print("Apos remover 40:")
    print("Em ordem:", tree.inorder())
    print("Altura:", tree.height())
    print("Rotacoes:", tree.rotations)


def test_llrb():
    print("\n=== TESTE LLRB ===")

    tree = LLRB()
    values = [10, 20, 30, 40, 50, 25]

    for v in values:
        tree.insert(v)

    print("Em ordem:", tree.inorder())
    print("Min:", tree.min())
    print("Max:", tree.max())
    print("Altura:", tree.height())
    print("Maior altura observada:", tree.max_height_observed)
    print("Rotacoes:", tree.rotations)
    print("Trocas de cor:", tree.color_flips)
    print("Busca 25:", tree.search(25))
    print("Busca 100:", tree.search(100))

    tree.remove(40)

    print("Apos remover 40:")
    print("Em ordem:", tree.inorder())
    print("Altura:", tree.height())
    print("Rotacoes:", tree.rotations)
    print("Trocas de cor:", tree.color_flips)


if __name__ == "__main__":
    test_bst()
    test_avl()
    test_llrb()