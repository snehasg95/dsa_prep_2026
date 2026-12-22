# Design a class to find the kth largest integer in a stream of values, including duplicates. E.g. the 2nd largest from [1, 2, 3, 3] is 3. The stream is not necessarily sorted.

import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k # We keep track of the k variable here, so we can use it in the add method later
        # Initialize a min heap
        self.min_heap = []
        # Push all the elements into the heap, alternatively we can also append the elements to a list first
        # and then call heapify on the list
        for num in nums:
            heapq.heappush(self.min_heap, num)

        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)

    def add(self, val: int) -> int:
        # Similar to how we pushed elements above, we add each element once when the method is called
        # But, also need to check the length has not breached the condition, if it does, we remove the element that is appropriate

        heapq.heappush(self.min_heap, val)

        if len(self.min_heap) > self.k:
            heapq.heappop(self.min_heap)

        return self.min_heap[0] # The top element is the kth largest element, after we have removed the min elements
        