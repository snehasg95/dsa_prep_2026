https://neetcode.io/problems/subsets/history?list=neetcode150&submissionIndex=0

class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []

        def dfs(i, curr):
            # base case - we stop when i completes iterating over the nums array, before that we take a shallow copy of curr
            if i >= len(nums):
                res.append(curr.copy())
                return

            # Choose case
            curr.append(nums[i])
            dfs(i+1, curr) # Since we need unique combs, we do i + 1

            # do not choose
            # Note: [7] for this single input this dont choose case is what ensures adding an empty [] after we popped 7 from the .pop step 
            # and it hits the base case so empty [] is added
            curr.pop()
            dfs(i+1, curr) # Similarly, to move onto the next one, we do i + 1
        
        dfs(0, [])
        return res
        