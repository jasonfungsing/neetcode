class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        res = []
        subset = []

        def helper(i):
            if i >= len(nums):
                res.append(subset.copy())
                return

            # decision to include nums[i]
            subset.append(nums[i])
            helper(i+1)

            # decision to not include nums[i]
            subset.pop()
            helper(i+1)
        
        helper(0)
        return res