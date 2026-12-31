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
