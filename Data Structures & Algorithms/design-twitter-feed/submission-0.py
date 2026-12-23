import heapq
from collections import defaultdict
from typing import List

class Twitter:
    def __init__(self):
        self.time = 0  # Decrements on each post so more recent tweets have smaller values
        self.tweetMap = defaultdict(list)  # userId -> list of [time, tweetId]
        self.followMap = defaultdict(set)  # userId -> set of followeeIds

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.time, tweetId])
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []  # Stores [time, tweetId, followeeId, index]

        # A user always sees their own tweets in their feed
        self.followMap[userId].add(userId)

        # Push the most recent tweet of every followee into the heap
        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) - 1
                time, tweetId = self.tweetMap[followeeId][index]
                minHeap.append([time, tweetId, followeeId, index - 1])

        heapq.heapify(minHeap)

        # Extract up to 10 most recent tweets
        while minHeap and len(res) < 10:
            time, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            
            # If this user has older tweets, push the next most recent one
            if index >= 0:
                next_time, next_tweetId = self.tweetMap[followeeId][index]
                heapq.heappush(minHeap, [next_time, next_tweetId, followeeId, index - 1])

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followMap[followerId].discard(followeeId)
        
