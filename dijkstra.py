import heapq
from typing import List


def dijkstra(graph, begin: int):
    distances = {begin: 0}
    pq = [(0, begin)]
    visited = set()
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        if current_node in visited:
            continue
        visited.add(current_node)
        for neighbour, weight in graph[current_node]:
            if neighbour not in visited:
                dist = current_dist + weight
                if neighbour in distances:
                    distances[neighbour] = min(distances[neighbour], dist)
                else:
                    distances[neighbour] = dist
                heapq.heappush(pq, (distances[neighbour], neighbour))
    return distances

def dijkstra_2(graph, begin: int):
    distances = {begin: 0}
    pq = [(0, begin)]
    while pq:
        current_dist, current_node = heapq.heappop(pq)
        if current_dist > distances[current_node]:
            continue
        for neighbour, weight in graph[current_node]:
            dist = current_dist + weight
            distances[neighbour, dist] = min(distances.get(neighbour, []), dist)
            heapq.heappush(pq, (distances[neighbour], neighbour))
    return distances
