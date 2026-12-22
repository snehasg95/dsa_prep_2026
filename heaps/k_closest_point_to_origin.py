https://neetcode.io/problems/k-closest-points-to-origin/question?list=neetcode150

# Have a helper function for the euclidean distance but since its (0,0) to (x,y) its just math.sqrt(x^2 + y^2)
# The question asks to return the K closest points to origin, which means, the distance should be minimum
# So we can use a max heap, so the larger distances can be popped off and the heap will contain the k closest points

import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        max_heap = []
        for point in points:
            dist = self.calc_dist(point)
            heapq.heappush(max_heap, (-dist, point)) # When pushing a tuple, the order matters, since it will sort based on the first index, at 0, so push distance then point in this order
        

        while len(max_heap) > k: # Pop off farther points until k
            heapq.heappop(max_heap)
        
        return [point for _, point in max_heap] # List comprehension

    def calc_dist(self, point):
        x, y = point[0], point[1]
        return math.sqrt(x **2 + y **2)