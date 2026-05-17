import unittest
import random
import time
from modules.Phase2.sorting import SortingAlgorithms


class TestSorting(unittest.TestCase):

    def test_bubble_sort(self):
        arr = [40, 10, 1999, 1995, 2001, 700]
        sorted_arr = SortingAlgorithms.bubble_sort(arr)
        steps = list(SortingAlgorithms.bubble_sort_steps(arr))
        final_state, final_highlight = steps[-1]
        self.assertEqual(final_state, sorted_arr)
        self.assertEqual(sorted_arr, [10, 40, 700, 1995, 1999, 2001])
        self.assertNotEqual(arr, sorted_arr)
        print("\nBubble Sort | Input:", arr)
        print("Bubble Sort Step| Output:", final_state)
        print("Bubble Sort | Output:", sorted_arr)

    def test_selection_sort(self):
        arr = [0, 35, -40, 1, -35, -1, 40]
        sorted_arr = SortingAlgorithms.selection_sort(arr)
        steps = list(SortingAlgorithms.selection_sort_steps(arr))
        final_state, final_highlight = steps[-1]
        self.assertEqual(final_state, sorted_arr)
        self.assertEqual(sorted_arr, [-40, -35, -1, 0, 1, 35, 40])
        print("\nSelection Sort | Input:", arr)
        print("Selection Sort Steps| Output:", final_state)
        print("Selection Sort | Output:", sorted_arr)

    def test_merge_sort(self):
        arr = [50, 110, 116, 103, 140, 5]
        sorted_arr = SortingAlgorithms.merge_sort(arr)
        steps = list(SortingAlgorithms.merge_sort_steps(arr))
        final_state, final_highlight = steps[-1]
        self.assertEqual(final_state, sorted_arr)
        self.assertEqual(sorted_arr, [5, 50, 103, 110, 116, 140])
        print("\nMerge Sort | Input:", arr)
        print("Merge Sort Step| Output:", final_state)
        print("Merge Sort | Output:", sorted_arr)

    def test_empty_and_single(self):
        self.assertEqual(SortingAlgorithms.bubble_sort([]), [])
        self.assertEqual(SortingAlgorithms.selection_sort([60]), [60])
        self.assertEqual(SortingAlgorithms.merge_sort([36]), [36])

    def test_reverse_sorted(self):
        arr = [8, 7, 6, 4, 1]
        expected = [1, 4, 6, 7, 8]
        self.assertEqual(SortingAlgorithms.bubble_sort(arr), expected)
        self.assertEqual(SortingAlgorithms.selection_sort(arr), expected)
        self.assertEqual(SortingAlgorithms.merge_sort(arr), expected)

    def test_benchmark(self):
        arr = [random.randint(1, 10000) for _ in range(100)]

        start = time.time()
        SortingAlgorithms.bubble_sort(arr)
        bubble_time = time.time() - start

        start = time.time()
        SortingAlgorithms.selection_sort(arr)
        selection_time = time.time() - start

        start = time.time()
        SortingAlgorithms.merge_sort(arr)
        merge_time = time.time() - start

        print(f"\nBenchmark Bubble Sort 100 items: {bubble_time:.4f} seconds")
        print(f"Benchmark Selection Sort 100 items: {selection_time:.4f} seconds")
        print(f"Benchmark Merge Sort 100 items: {merge_time:.4f} seconds")


if __name__ == "__main__":
    unittest.main()
