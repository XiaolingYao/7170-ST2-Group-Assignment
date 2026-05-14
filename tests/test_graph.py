import unittest
from modules.Phase2.graph import Graph


class TestGraph(unittest.TestCase):

    def test_add_vertices_edges(self):
        g = Graph()
        g.add_vertex("A")
        g.add_vertex("B")
        g.add_edge("A", "B")

        print("Add Vertices & Edges > Adjacency list:", g.graph)

        self.assertIn("A", g.graph)
        self.assertIn("B", g.graph)
        self.assertIn("B", g.graph["A"])
        self.assertIn("A", g.graph["B"])
        print()

    def test_directed_edges(self):
        g = Graph(directed=True)
        g.add_vertex("A")
        g.add_vertex("B")
        g.add_edge("A", "B")

        print("Directed Edges > Adjacency list:", g.graph)

        self.assertIn("B", g.graph["A"])
        self.assertNotIn("A", g.graph["B"])
        print()

    def test_weighted_edges(self):
        g = Graph(weighted=True)
        g.add_vertex("A")
        g.add_vertex("B")
        g.add_edge("A", "B", weight=10)

        print("Weights of Edges:", g.weights)

        self.assertEqual(g.weights[("A", "B")], 10)
        self.assertEqual(g.weights[("B", "A")], 10)
        print()

    def test_bfs(self):
        g = Graph()
        for v in ["A", "B", "C", "D"]:
            g.add_vertex(v)
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("B", "D")

        order = g.bfs("A")
        print("BFS order:", order)

        self.assertEqual(order, ["A", "B", "C", "D"])
        print()

    def test_dfs(self):
        g = Graph()
        for v in ["A", "B", "C", "D"]:
            g.add_vertex(v)
        g.add_edge("A", "B")
        g.add_edge("A", "C")
        g.add_edge("B", "D")

        order = g.dfs("A")
        print("DFS order:", order)

        self.assertEqual(order, ["A", "B", "D", "C"])
        print()

    def test_cycle_detection(self):
        g = Graph()
        for v in ["A", "B", "C"]:
            g.add_vertex(v)
        g.add_edge("A", "B")
        g.add_edge("B", "C")
        g.add_edge("C", "A")

        print("Cycle graph adjacency:", g.graph)
        self.assertTrue(g.has_undirected_cycle())

        g2 = Graph()
        for v in ["X", "Y", "Z"]:
            g2.add_vertex(v)
        g2.add_edge("X", "Y")
        g2.add_edge("Y", "Z")

        print("Acyclic graph adjacency:", g2.graph)

        self.assertFalse(g2.has_undirected_cycle())
        print()


if __name__ == "__main__":
    unittest.main()
