"""Deterministic topological ordering for a directed dependency graph."""
from collections import deque


def topological_order(graph: dict) -> list:
    """Map each hashable node to its outgoing neighbors; reject directed cycles.

    Neighbor-only nodes are included; duplicate edges are ignored.
    Time and memory are O(V+E); tie order follows input insertion order.
    """
    adjacency = {}
    indegree = {}
    for source, neighbors in graph.items():
        adjacency.setdefault(source, {})
        indegree.setdefault(source, 0)
        for target in neighbors:
            indegree.setdefault(target, 0)
            adjacency.setdefault(target, {})
            if target not in adjacency[source]:
                adjacency[source][target] = None
                indegree[target] += 1
    ready = deque(v for v, degree in indegree.items() if degree == 0)
    order = []
    while ready:
        source = ready.popleft()
        order.append(source)
        for target in adjacency[source]:
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
    if len(order) != len(indegree):
        raise ValueError("Directed graph contains a cycle")
    return order
