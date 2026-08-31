import random
from heapq import *
from collections import deque

import networkx as nx
import matplotlib.pyplot as plt

class Graph:
    def __init__(self, size=10):
        self.graph = {i: [] for i in range(size)}
        for i in range(size):
            for j in range(i + 1, size):
                if random.random() < 0.4:
                    weight = random.randint(1, size - 1)
                    self.graph[i].append((j, weight))
                    self.graph[j].append((i, weight))

    def bfs(self, begin: int, end: int) -> bool:
        visited = {begin}
        queue = deque()
        queue.append(begin)
        while queue:
            current = queue.popleft()
            for node, _ in self.graph[current]:
                if node == end:
                    return True
                if node not in visited:
                    queue.append(node)
                    visited.add(node)
        return False

    def dfs(self, begin: int, end: int) -> bool:
        visited = {begin}
        stack = [begin]
        while stack:
            current = stack.pop()
            for node, _ in self.graph[current]:
                if node == end:
                    return True
                if node not in visited:
                    stack.append(node)
                    visited.add(node)
        return False

    def cycle(self) -> bool:
        visited = set()
        path = set()
        def backtrack(node: int) -> bool:
            visited.add(node)
            path.add(node)
            for node, _ in self.graph.get(node, []):
                if node not in visited:
                    if backtrack(node):
                        return True
                    elif node in path:
                        return True
            path.remove(node)
            return False
        for node, _ in self.graph.items():
            if backtrack(node):
                return True
        return False

    def dijkstra(self, begin: int, end: int) -> int:
        distances = {begin: 0}
        pq = [(0, begin)]
        visited = set()
        while pq:
            current_dist, node = heappop(pq)
            if node in visited:
                continue
            visited.add(node)
            for neighbour, weight in self.graph[node]:
                if neighbour not in visited:
                    dist = current_dist + weight
                    if neighbour in distances:
                        distances[neighbour] = min(distances[neighbour], dist)
                    else:
                        distances[neighbour] = dist
                    heappush(pq, (distances[neighbour], neighbour))
        return distances[end] if end in distances else -1

    def a_star(self, begin: int, end: int) -> int:
        visited = set()
        pq = [(0, 0, begin, [])] # heuristic, real, node, path
        while pq:
            h, dist, node, path = heappop(pq)
            if node in visited:
                continue
            visited.add(node)
            path = path + [node]
            if node == end:
                return dist
            for neighbour, weight in self.graph[node]:
                if neighbour not in visited:
                    g = dist + weight
                    h = 0
                    heappush(pq, (g + h, g, neighbour, path))
        return -1

    def visualize(self):
        G = nx.DiGraph()

        for node, edges in self.graph.items():
            for neighbor, weight in edges:
                G.add_edge(node, neighbor, weight=weight)

        pos = nx.spring_layout(G)
        edge_labels = nx.get_edge_attributes(G, 'weight')

        nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2000, font_size=14, arrows=True)
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color='red')

        plt.title("Graph Visualization")
        plt.show()

    # def cycles(self) -> bool:
    #     visited = set()
    #     stack = [0]
    #     while stack:
            

