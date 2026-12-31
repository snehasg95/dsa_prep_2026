# Recursion 

## This is the core tool for subsequent patterns like DFS & Backtracking 

### How it works
- Recursion is a function calling itself on a smaller input, e.g. f(n) calls f(n - 1)
- Each call pushes a new frame onto the call stack
- Return pops that frame, and the caller resumes right after the recursive call
- Code before the recursive call runs on the way down; code after it runs on the way back up.

A base case stops the recursion. Without one, the stack overflows (RecursionError in Python).

### Finding the base case

Ask: what is the smallest input whose answer I know without recursing?

Every path must reach a base case (either a target sum reached or input == 0 etc)
Some problems need more than one (e.g. Fibonacci)

### Backtracking
Recursion that searches through choices: choose, explore, un-choose

def solve():
    result = []

    def backtrack(path):
        if is_complete(path):            # base case
            result.append(path[:])       # save a copy
            return

        for choice in options(path):
            if not is_valid(choice, path):
                continue                 # prune dead ends
            path.append(choice)          # choose
            backtrack(path)              # explore
            path.pop()                   # un-choose

    backtrack([])
    return result

Un-choose after every recursive call, not only on dead ends
Undo everything you changed (path, used, the board, etc.)

Note - path[:] is a shallow copy, not a deepcop

#### Why copy the path?

- All stack frames point to the same list, like a shared whiteboard
- result.append(path) stores a reference to it, so later pop() calls also change the "saved" answer
- path[:] is a shallow copy: enough for numbers and strings
- For nested data that keeps changing, use [row[:] for row in board] or copy.deepcopy(board)

#### When to use it
The problem asks for all combinations, permutations or paths, or any valid arrangement
The answer is built one choice at a time
Input is small, since the search is often exponential or factorial

If you only need a count or best value and subproblems repeat, consider dynamic programming

## The pattern is choose, pop, dont choose, but how do we know what index to use?

## Choosing the next index: `i` or `i + 1`?

`i` is the element I'm deciding on right now.

- Pass `i` to stay on this element, so it can be chosen again.
- Pass `i + 1` to move on, so this element is never considered again on this path.

| Problem | Choose | Don't choose |
|---|---|---|
| Combination Sum (reuse allowed) | `i` | `i + 1` |
| Subsets (unique numbers) | `i + 1` | `i + 1` |
| Combination Sum II (duplicates in input) | `i + 1` | skip copies, then `i + 1` |

### Why

- **Combination Sum, choose → `i`:** the same element can be used any number of times. It still terminates because the numbers are positive, so `total` keeps growing until it reaches or passes `target`.
- **Subsets and Combination Sum II, choose → `i + 1`:** each index can be used at most once.
- **Don't choose → `i + 1`:** I've said no to this element, so move on. Passing `i` would ask the same question forever.
- **Duplicates:** `i + 1` does not skip equal values, only the current index. Equal values at different indices can both be chosen.

### Skipping duplicates (don't-choose branch only)

Sort the array first so equal values are adjacent.

    curr.pop()
    while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
        i += 1                  # stop on the last copy
    dfs(i + 1, curr, total)     # first new value

This prevents the same combination from being generated twice

## Time & Space Complexity
- It's O(n · 2ⁿ): there are 2ⁿ subsets, and copying each one takes up to O(n). The recursion uses O(n) extra space, not counting the output.

- When, we sort, O(n log n)  +  O(n · 2ⁿ)  =  O(n · 2ⁿ)
But the sorting N log N is negligible and can be dropped 