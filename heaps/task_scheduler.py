https://neetcode.io/problems/task-scheduling/question?list=neetcode150

import heapq
import deque
# The idea is to use a heap to store the frequency of the tasks. Why freq? 
# Because the higher freq task, once processed, we can try to fit in the next freq task since every task has a cooldown
# Now, how do we track the cooldown? We can use Queues, since they are FIFO, whats getting added first, is also the task
# That will be ready for processing in that same order. Vs a Stack which is LIFO
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks) # This gives a hashmap of each task and its freq
        max_heap = [] # Max heap, because we want to process higher freq tasks first
        queue = deque()

        for cnt in count.values():
            heapq.heappush(max_heap, -cnt)
        
        # Usually we have a k and a while loop to pop, but here we do so until the heap or queue is empty
        time = 0
        while max_heap or queue:
            time += 1

            if max_heap:
                cnt = 1 + heapq.heappop(max_heap)
                if cnt:
                    queue.append([cnt, time + n])

            if queue:
                if queue[0][1] == time:
                    heapq.heappush(max_heap, queue.popleft[0][0]) # No need of negating here since its negated in the heap
        
        return time

