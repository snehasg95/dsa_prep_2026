https://neetcode.io/problems/subsets-ii/history?list=neetcode150&submissionIndex=1

class Solution:
    # Time - O (N log N) for sorting + O(N * 2^N) and the latter dominates
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        def dfs(i, curr):
            # Base case
            if i >= len(nums):
                res.append(curr.copy())
                return

            # Choose
            curr.append(nums[i])
            dfs(i + 1, curr) # We want to skip choosing the "just added" number so move to i + 1

            # do not choose
            curr.pop()

            # we need to skip all duplicates of the number we did not want to choose
            # Boundary check must include + 1 since we are comparing neighbors
            # Also, we do i+1 < and NOT <= since when we do i + 1 we need one number next to it so the bounds cannot be until <= where the equal could denote the last number in the array
            while (i + 1) < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            
            # At the end of the while loop, we are at the last number duplicate occurrence, hence we do i + 1

            dfs(i + 1, curr)

        dfs(0, [])
        return res
        