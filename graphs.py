"""
Graph stuff
"""

from collections import defaultdict, deque


class Graph:
    def __init__(self, n: int, directed: bool = True):
        self.n = n
        self.directed = directed
        self.adjacency_list = defaultdict(list)

    def add_edge(self, u: int, v: int):
        self.adjacency_list[u].append(v)
        if not self.directed:
            self.adjacency_list[v].append(u)

    def remove_edge(self, u: int, v: int):
        self.adjacency_list[u].remove(v)
        if not self.directed:
            self.adjacency_list[v].remove(u)

    def add_vertex(self, v: int):
        self.adjacency_list[v] = []

    def remove_vertex(self, v: int):
        del self.adjacency_list[v]
        for u in self.adjacency_list:
            self.adjacency_list[u].remove(v)

    def get_neighbors(self, v: int) -> List[int]:
        return self.adjacency_list[v]

    def get_vertices(self) -> List[int]:
        return list(self.adjacency_list.keys())

    def get_edges(self) -> List[Tuple[int, int]]:
        edges = []
        for u in self.adjacency_list:
            for v in self.adjacency_list[u]:
                edges.append((u, v))
        return edges


def example_edge_list() -> List[Tuple[int, int]]:
    return [(0, 1), (1, 2), (0, 3), (3, 4), (3, 6), (3, 7), (4, 2), (4, 5), (5, 2)]


def elist_to_adjacency_matrix(
    n: int, edge_list: List[Tuple[int, int]], directed: bool = True
) -> List[List[int]]:
    matrix = [[0] * n for _ in range(n)]
    for u, v in edge_list:
        matrix[u][v] = 1
        if not directed:
            matrix[v][u] = 1
    return matrix


def elist_to_adjacency_list(
    edge_list: List[Tuple[int, int]], directed: bool = True
) -> dict[int, List[int]]:
    alist = defaultdict(list)
    for u, v in edge_list:
        alist[u].append(v)
        if not directed:
            alist[v].append(u)
    return alist


def recursive_traverse(source_val: int, adjacency_list: dict[int, List[int]]):
    def dfs(node: int):
        print(node, end=" ")
        for nei in adjacency_list[node]:
            if nei not in visited:
                visited.add(nei)
                dfs(nei)

    visited = set()
    visited.add(source_val)
    dfs(source_val)
    print()


def iterative_traverse(source_val: int, adjacency_list: dict[int, List[int]]):
    visited = set()
    visited.add(source_val)
    stk = [source_val]

    while stk:
        node = stk.pop()
        print(node, end=" ")
        for nei in adjacency_list[node]:
            if nei not in visited:
                visited.add(nei)
                stk.append(nei)
    print()


def bfs_traverse(source_val: int, adjacency_list: dict[int, List[int]]):
    visited = set()
    visited.add(source_val)
    q = deque([source_val])

    while q:
        node = q.popleft()
        print(node, end=" ")
        for nei in adjacency_list[node]:
            if nei not in visited:
                visited.add(nei)
                q.append(nei)

    print()


def main():
    print("Running graph.py")

    n = 8
    elist = example_edge_list()

    # amat = elist_to_adjacency_matrix(n, elist)
    alist = elist_to_adjacency_list(elist)

    # print("Adjacency Matrix:")
    # for row in amat:
    #     print(row)

    print("\nAdjacency List:")
    for node, neighbors in alist.items():
        print(f"{node}: {neighbors}")

    print("Recursive Traversal:")
    recursive_traverse(0, alist)

    print("Iterative Traversal:")
    iterative_traverse(0, alist)

    print("bfs traversal:")
    bfs_traverse(0, alist)


if __name__ == "__main__":
    main()
