import unittest

from modules.Phase3.pathfinding_puzzle import find_path
from modules.Phase3.dynamic_programming_puzzle import count_paths


class TestPhase3(unittest.TestCase):

    def test_pathfinding(self):
        grid = [[0 for _ in range(15)] for _ in range(15)]

        start = (0, 0)
        end = (14, 14)

        path, visited = find_path(grid, start, end)

        self.assertTrue(len(path) > 0)
        self.assertEqual(path[0], start)
        self.assertEqual(path[-1], end)

        print("\nPathfinding Test Passed")
        print("Path Length:", len(path))

    def test_dynamic_programming(self):
        grid = [[0 for _ in range(10)] for _ in range(10)]

        dp, total_paths = count_paths(grid)

        self.assertGreater(total_paths, 0)

        print("\nDynamic Programming Test Passed")
        print("Total Paths:", total_paths)


if __name__ == "__main__":
    unittest.main() 