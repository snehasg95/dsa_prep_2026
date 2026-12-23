class Solution:
    # Optimized solution - Instead use a heap to store the k elements we need
    # We need the top frequent elements, so we should be popping the smaller freq elements thus a min heap
    # Similar to the coordinates problem, we should push a tuple but the order matters
    # (freq, value) since the first element is what is used to compare and sort
    import heapq
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        min_heap = []
        for key, freq in count.items():
            heapq.heappush(min_heap, (freq, key))
        
        while len(min_heap) > k:
            heapq.heappop(min_heap)
        
        return [val for _, val in min_heap]



# Brute Force
class Solution:
    # Brute Force - Have a hashmap with the freq, sort it in reverse order and return the top k elements
    # O (N log N)
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums) # hashmap of the nums
        # sorted(count) --Iterates over keys and by default compares them
        # key=count.get says sort by freq & :k take the first k elements
        return (sorted(count, key=count.get, reverse=True))[:k]
        