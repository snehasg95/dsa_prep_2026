class Solution:
    # This problem contains unique numbers and they can be used multiple times to form a combination
    # Time and Space - O(2 ^ (height of the tree)) in other words exponential
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # result array
        res = []

        def dfs(i, current, total):
            # Base case - when we should stop recursion
                # Either when total == target (or) when i breaches the index condition or when total exceeds target
                if total == target:
                    res.append(current.copy()) # Shallow copy so we dont overwrite the current array since its one ref and passed to every func call
                    return
                
                if i >= len(nums) or total > target:
                    return

                # choose 
                current.append(nums[i])
                dfs(i, current, total + nums[i])

                # dont choose
                # First pop previous path
                current.pop()
                dfs(i+1, current, total) # Move to i + 1 to check the next combination with current total

        
        dfs(0, [], 0) # Start ther actual recursive call with index 0, empty current array and 0 total to begin with
        return res