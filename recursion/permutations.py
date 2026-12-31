https://neetcode.io/problems/permutations/history?list=neetcode150&submissionIndex=0
# Unlike other problems combination, subsets, where we pick a number and dont revisit it backwards again, permutations is like filling the slots in all possible ways
# The core idea is to work on smaller sub arrays and try to fit the excluded element in all possible i positions possible

# Time - If array is [1,2,3] the permutations possible are 1 * 2 * 3 that is n! and each insert is another n and for n such times is N^2
    # That is n! * N^2 but ~= n!
    # Space - Also n! * N for the maintaining of each such list
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # Base Case - empty list has one possible permutation i.e []
        if len(nums) == 0:
            return [[]]

        perms = self.permute(nums[1:]) # We iterate on the nums from index 1 onwards excluding nums[0]
        res = []
        
        # Below is a n^2 nested loop
        for p in perms: # For example [[2,3], [3,2]] if we exlude nums[0]
            for i in range(len(p) + 1): # Why + 1 since we want to add the nums[0] to the end position after the num as well
                p_copy = p.copy()
                p_copy.insert(i, nums[0]) # Loop over every i value and insert nums[0]
                # After each insert, we have a permutation, we can add it to res
                res.append(p_copy)
        
        return res
        