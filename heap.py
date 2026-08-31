from heapq import *
from typing import List

# Leetcode 1882
def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
    n = len(servers)
    m = len(tasks)
    free = []
    used = []
    for i in range(n):
        free.append((servers[i], i))
    heapify(free)
    result = []
    for i in range(m):
        while used and used[0][0] <= i:
            time, weight, idx = heappop(used)
            heappush(free, (weight, idx))
        if free:
            weight, idx = heappop(free)
            heappush(used, (i + tasks[i], weight, idx))
        else:
            time, weight, idx = heappop(used)
            heappush(used, (time + tasks[i], weight, idx))
        result.append(idx)
    return result

# Leetcode 1834
def getOrder(self, tasks: List[List[int]]) -> List[int]:
    n = len(tasks)
    backlog = []
    for i in range(n):
        backlog.append((tasks[i][0], tasks[i][1], i))
    heapify(backlog)
    available = []
    result = []
    i = backlog[0][0]
    while len(result) < n:
        while backlog and backlog[0][0] <= i:
            start, time, idx = heappop(backlog)
            heappush(available, (time, idx))
        if available:
            time, idx = heappop(available)
            result.append(idx)
            i += time
        else:
            i = backlog[0][0]
    return result