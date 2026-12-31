class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        subsets, curset = [],[]
        self.helper(0, nums, subsets, curset)
        return subsets
    
    def helper(self, i, nums, subsets, curset):
        if i >= len(nums):
            subsets.append(curset.copy())
            return
        
        # include current one
        curset.append(nums[i])
        self.helper(i+1, nums, subsets, curset)

        # exclude current one
        curset.pop()
        self.helper(i+1, nums, subsets, curset)