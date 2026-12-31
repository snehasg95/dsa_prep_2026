class Solution:
    # Same concept as the regular sum, but the key here is the sorting, then while loop to skip duplicates as well as the condition for the choose and dont choose cases
    # O(n log n)  +  O(n · 2ⁿ)  =  O(n · 2ⁿ)
        # sort     +     backtracking
        # So O(N * 2^n) dominates
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        res = []
        candidates.sort() # So the duplicates are next to each other and easier to skip them within the dfs

        def dfs(i, curr, total):
            # Base case
            if total == target:
                res.append(curr.copy())
                return

            if i >= len(candidates) or total > target:
                return

            # Choose
            curr.append(candidates[i])
            dfs(i + 1, curr, total + candidates[i]) # doesnt prevent duplicates, but guarantees current index element is chosen only once

            # dont choose - this is the case when we have duplicates we want to skip
            curr.pop()

            # Skip ALL neighboring duplicates
            while (i + 1 < len(candidates)) and candidates[i] == candidates[i + 1]: # Check the neighboring values for duplicates while keeping the i+ 1 bound so we dont breach the bounds of the array
                i += 1 # Stops at the last occurring duplicate
            
            dfs(i + 1, curr, total) #  i+ 1 is the next occurring new number

        dfs(0, [], 0)
        return res

        