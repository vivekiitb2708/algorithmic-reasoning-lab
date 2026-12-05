import random
import unittest

from algorithms.dependency_order import topological_order


class DependencyTests(unittest.TestCase):
    def test_duplicate_and_neighbor_only(self):
        self.assertEqual(topological_order({"a":["b","b"]}), ["a","b"])

    def test_empty(self):
        self.assertEqual(topological_order({}), [])

    def test_cycle(self):
        for graph in ({"a":["a"]}, {"a":["b"],"b":["a"]}):
            with self.assertRaises(ValueError):
                topological_order(graph)

    def test_random_dags(self):
        rng = random.Random(2708)
        for _ in range(100):
            nodes = list(range(12))
            rng.shuffle(nodes)
            graph = {v: [] for v in nodes}
            for i, u in enumerate(nodes):
                graph[u] = [v for v in nodes[i+1:] if rng.random() < 0.3]
            order = topological_order(graph)
            self.assertEqual(set(order), set(nodes))
            self.assertEqual(len(order), len(nodes))
            pos = {v:i for i,v in enumerate(order)}
            self.assertTrue(all(pos[u] < pos[v] for u, vs in graph.items() for v in vs))
