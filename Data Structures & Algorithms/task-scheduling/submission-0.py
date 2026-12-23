from collections import Counter
from typing import List

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_freq = max(counts.values())
        
        # Count how many tasks have the exact same max_freq
        max_count = sum(1 for freq in counts.values() if freq == max_freq)
        
        # Calculate minimum cycles based on the most frequent task(s)
        cycles = (max_freq - 1) * (n + 1) + max_count
        
        # If there are enough tasks to fill all idle slots without extra idles,
        # the answer is just the total number of tasks.
        return max(len(tasks), cycles)
        