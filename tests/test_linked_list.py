import unittest
import time
import random
from modules.Phase1.double_linked_list import DoublyLinkedList
from modules.Phase1.single_linked_list import SinglyLinkedList


class TestLinkedList(unittest.TestCase):
    def test_insert_delete_reverse(self):
        dL = DoublyLinkedList()
        sL = SinglyLinkedList()
        list_to_pair = []
        for i in range(1000):
            dL.insert_at_index(i, 0)
            sL.insert_at_index(i, 0)
            list_to_pair.append(i)
        dL.reverse()
        sL.reverse()
        self.assertEqual(dL.to_list(), list_to_pair)
        self.assertEqual(sL.to_list(), list_to_pair)

        for j in range(10, 50):
            dL.delete_value(j)
            sL.delete_value(j)
            list_to_pair.remove(j)

        self.assertEqual(dL.to_list(), list_to_pair)
        self.assertEqual(sL.to_list(), list_to_pair)


    def test_error(self):
        dL = DoublyLinkedList()
        sL = SinglyLinkedList()
        for i in range(1000):
            dL.insert_at_index(i, 0)
            sL.insert_at_index(i, 0)

        self.assertFalse(dL.delete_value(2000))
        self.assertFalse(dL.insert_at_index(10,2000))
        self.assertFalse(sL.delete_value(2000))
        self.assertFalse(sL.insert_at_index(10, 2000))

    def test_benchmark(self):
        dL = DoublyLinkedList()
        for i in range(1000):
            dL.insert_at_index(i, 0)
        start = time.time()
        # n = 10**6
        # n = 10 ** 7
        n = 10 ** 3
        for i in range(n):
            dL.insert_at_index(i, random.randint(0, 999))
        for i in range(n):
            dL.delete_value(i)
        end = time.time()
        elapsed = end - start
        print(f"Benchmark DL insert/delete {n} items: {elapsed:.4f} seconds")

        sL = SinglyLinkedList()
        for i in range(1000):
            sL.insert_at_index(i, 0)
        start = time.time()
        # n = 10**6
        # n = 10 ** 7
        n = 10 ** 3
        for i in range(n):
            sL.insert_at_index(i, random.randint(0, 999))
        for i in range(n):
            sL.delete_value(i)
        end = time.time()
        elapsed = end - start
        print(f"Benchmark SL insert/delete {n} items: {elapsed:.4f} seconds")


if __name__ == "__main__":
    unittest.main()
