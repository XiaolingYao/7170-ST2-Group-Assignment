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

    def test_random_events(self):
        h = Heap()
        for _ in range(20):
            key, val = h.generate_random_event()
            h.insert(key, val)

        for i in range(len(h.heap)):
            left = 2 * i + 1
            right = 2 * i + 2
            if left < len(h.heap):
                self.assertLessEqual(h.heap[i][0], h.heap[left][0])
            if right < len(h.heap):
                self.assertLessEqual(h.heap[i][0], h.heap[right][0])

        print("Final heap:", h.heap)
        print()

if __name__ == "__main__":
    unittest.main()
