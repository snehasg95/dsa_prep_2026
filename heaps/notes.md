# Priority Queues 

## Heaps are the data structures used to implement Priority Queues, are a complete binary tree (meaning fully balanced), and gurantees the min value is the root and every subtree has the children's values greater than the parent node itself.

## Python implementation (`import heapq`)
- `heapq` is a **min-heap only**. For a max-heap, negate values on push and negate back on pop.
- The heap is just a list. Only `h[0]` is guaranteed to be the smallest; the rest is NOT sorted.

- import heapq to implement heaps in Python which looks similar to the list []
- After a heap push or pop, the tree balances itself again
- push, pop, peek are the operations allowed
    - heapq.heappush(heap, element)
    - heapq.heappop(heap)
    - heapq.heapify(list) --> Converts a plain list into a heap following the heap property
    - heap[0] --> Peeking (or) Accessing the element in the heap

- for index i, children are 2i+1 and 2i+2, parent is (i-1)//2 --> This is how heapify would construct the heap

### Time and Space Complexities
The heap guarantees pushing or popping an element, balances the binary tree inturn, where children's values are >= parent node values.
It is important to note that, heaps never guarantee the fully ordered elements in the list, but the minimum is always at the top with every shuffle

As a result, pushing and popping an element, is possible in O(log N) time since a heap is a complete binary tree, so its height is log N. Push and pop move along a single root-to-leaf path, so the cost is O(log N).

Doing n pushes/pops: O(n log n). Space: O(n).

## Patterns

Before all the below patterns, its highly important to understand whether the question is looking for what needs to be popped out (like comparing stone weights) or what remains in the heap (like the largest element in the heap) - decide min or max heap accordingly

### Tuples
Tuples compare left to right, so put the priority FIRST: `(-dist, point)`.
If priorities tie, Python compares the next element, which errors if it is not
comparable (e.g. dicts, custom objects). Fix: add a tiebreaker, `(priority, count, item)`
Problem Type - Euclidean coordinates distance problem

### Max-heap
Push `-x`, pop and return `-heappop(h)`. Peek is `-h[0]`

- **Top K largest**: keep a MIN-heap of size k. Top = kth largest. Pop when size > k (If we want the larger numbers to retain, we need to remove the min, so min heap)
- **Top K smallest / closest**: keep a MAX-heap of size k (negate). Top = kth smallest (Opposite reasoning to above)
  - Both are O(n log k) time, O(k) space. (Better than sorting when k << n.)
- Repeatedly take the 2 largest/smallest (e.g. Last Stone Weight)
- Merge k sorted lists (heap of each list's current head)

## Common bugs
- Forgetting `heapq.` functions take the list as an argument (`heappop(h)`, not `h.heappop()`)
- `heapify` takes one argument and returns None
- Peeking an empty heap -> IndexError
- Putting the point before the distance in the tuple
- Assuming `h[-1]` is the max or `h[1]` is the second smallest
- Correct while loop condition, so we retain the K elements needed and correctly break out of the loop
