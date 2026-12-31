class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        subsets,curset = [],[]
        self.helper(0, nums,subsets, curset)
        return subsets

    def helper(self,i, nums, subsets, curset):
        if i >= len(nums):
            subsets.append(curset.copy())
            return
        
        # include current one
        curset.append(nums[i])
        self.helper(i+1, nums, subsets, curset)

        # exclude current one
        while i+1 < len(nums) and nums[i] == nums[i+1]:
            i += 1
        curset.pop()
        self.helper(i+1, nums, subsets, curset)
        


        