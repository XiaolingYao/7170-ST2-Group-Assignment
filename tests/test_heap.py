import unittest
from modules.Phase2.heap import Heap


class TestHeap(unittest.TestCase):

    def test_insert_extract(self):
        h = Heap()
        h.insert(3, "Wed")
        h.insert(1, "Mon")
        h.insert(2, "Tue")

        print("Heap after inserts:", h.heap)

        self.assertEqual(h.extract_min(), (1, "Mon"))
        self.assertEqual(h.extract_min(), (2, "Tue"))
        self.assertEqual(h.extract_min(), (3, "Wed"))
        self.assertIsNone(h.extract_min())  # empty

        print("Heap after extractions:", h.heap)
        print()

    def test_peek(self):
        h = Heap()
        h.insert(5, "Fri")
        h.insert(2, "Tue")
        self.assertEqual(h.peek(), (2, "Tue"))
        print("Heap:", h.heap)
        print("Peek returned:", h.peek())
        print()

    def test_clear(self):
        h = Heap()
        for i in range(5):
            h.insert(i, str(i))
        print("Before clear:", h.heap)
        h.clear()
        print("After clear:", h.heap)
        self.assertEqual(h.heap, [])
        self.assertIsNone(h.peek())
        print()

if __name__ == "__main__":
    unittest.main()
