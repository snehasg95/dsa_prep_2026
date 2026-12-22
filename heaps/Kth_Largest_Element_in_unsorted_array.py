https://neetcode.io/problems/kth-largest-element-in-an-array/question?list=neetcode150

# Intuition - Use a min heap, since we NEED to retain the largest elements in the heap

import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        self.min_heap = []

        for num in nums:
            heapq.heappush(self.min_heap, num)
        

        while len(self.min_heap) > k:
            heapq.heappop(self.min_heap)


        return self.min_heap[0]        