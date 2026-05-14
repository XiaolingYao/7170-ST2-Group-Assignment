import random
import unittest
import time
from modules.Phase1.bst import BST

class TestBST(unittest.TestCase):
    def test_insert_delete(self):
        bst = BST()
        values = list(range(20))
        random.shuffle(values)
        for v in values:
            bst.insert(v)

        self.assertEqual([node.value for node in bst.inorder()], list(range(20)))

        for v in values:
            bst.delete(v)
        self.assertEqual([node.value for node in bst.inorder()], [])

    def test_traversals(self):
        bst = BST()
        values = [50, 30, 70, 20, 40, 60, 80]
        for v in values:
            bst.insert(v)
        self.assertEqual([node.value for node in bst.inorder()],[20, 30, 40, 50, 60, 70, 80])
        self.assertEqual([node.value for node in bst.preorder()],[50, 30, 20, 40, 70, 60, 80])
        self.assertEqual([node.value for node in bst.postorder()],[20, 40, 30, 60, 80, 70, 50])


    def test_error(self):
        bst = BST()
        self.assertFalse(bst.delete(1))

    def test_benchmark(self):
        bst = BST()
        n = 10 ** 3 # keep the benchmark in smaller datasize to enable auto test when launching the app
        values = list(range(n))
        random.shuffle(values)

        start = time.time()
        for v in values:
            bst.insert(v)
        for v in values:
            bst.delete(v)
        end = time.time()
        elapsed = end - start
        print(f"Benchmark BST insert/delete {n} items: {elapsed:.4f} seconds")


if __name__ == "__main__":
    unittest.main()