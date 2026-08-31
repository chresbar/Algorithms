import heapq
from typing import List

# Leetcode 435
def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
    n = len(intervals)
    intervals.sort(key=lambda x: x[1])
    result = 0
    last = 0
    for i in range(1, n):
        if intervals[i][0] < intervals[last][1]:
            result += 1
        else:
            last = i
    return result

# Leetcode 253
def minMeetingRooms(intervals):
    if not intervals:
        return 0

    # Sort meetings by start time
    intervals.sort(key=lambda x: x[0])

    # Min-heap storing end times of meetings in use
    rooms = []

    for start, end in intervals:
        # If the earliest ending meeting has finished,
        # reuse that room
        if rooms and rooms[0] <= start:
            heapq.heappop(rooms)

        # Allocate this meeting to a room
        heapq.heappush(rooms, end)

    # Number of rooms needed = number of active rooms
    return len(rooms)