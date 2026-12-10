import heapq
from typing import List

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Turn stones into a Max-Heap by negating all values
        max_heap = [-s for s in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            first = -heapq.heappop(max_heap)   # heaviest stone (y)
            second = -heapq.heappop(max_heap)  # second heaviest stone (x)

            if first != second:
                heapq.heappush(max_heap, -(first - second))

        # Return remaining weight, or 0 if all stones were destroyed
        return -max_heap[0] if max_heap else 0