import heapq
from typing import List

class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        # Sort intervals by start point
        intervals.sort()
        
        # Pair queries with their original indices and sort by query value
        sorted_queries = sorted((q, idx) for idx, q in enumerate(queries))
        
        res = [-1] * len(queries)
        min_heap = []  # Stores (length, right)
        i = 0
        n = len(intervals)
        
        for q, idx in sorted_queries:
            # Add all intervals that start at or before the current query
            while i < n and intervals[i][0] <= q:
                left, right = intervals[i]
                length = right - left + 1
                heapq.heappush(min_heap, (length, right))
                i += 1
            
            # Remove intervals that end before the current query
            while min_heap and min_heap[0][1] < q:
                heapq.heappop(min_heap)
                
            # The top of the min-heap is the shortest valid interval
            if min_heap:
                res[idx] = min_heap[0][0]
                
        return res
