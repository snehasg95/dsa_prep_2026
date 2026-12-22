# https://neetcode.io/problems/last-stone-weight/question?list=neetcode150
import heapq

# If we want to calc the diff of weights between the 2 heaviest stones at every time, we need to be able to pop
# the 2 heaviest stones everytime, which means, we need a max heap
# The while condition should run as long as there are atleast 2 stones to compare the weights

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        self.max_heap = []

        # Build the max heap first by pushing the negative of the stone weights
        for stone_weight in stones:
            heapq.heappush(self.max_heap, -(stone_weight))

        while len(self.max_heap) >= 2: # It should be >= since we MUST have 2 stones to compare the weights
            stone_1 = -(heapq.heappop(self.max_heap))
            stone_2 = -(heapq.heappop(self.max_heap))

            if stone_1 > stone_2:
                heapq.heappush(self.max_heap, -(stone_1 - stone_2))
            else:
                heapq.heappush(self.max_heap, -(stone_2 - stone_1))
            
            # No need to handle the case where stone_1 == stone_2, since the stone will be destroyed and we will not push it back into the heap

        
        # At this stage, we will have either 1 stone with a weight left or none if they cancel each other
        # So handle the edge case correctly here

        return -(heapq.heappop(self.max_heap)) if self.max_heap else 0

    
        