class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        combs, curcomb = [],[]
        self.helper(0, combs, curcomb, nums, target)
        return combs

    
    def helper(self, i, combs, curcomb, nums, target):
        if sum(curcomb) == target:
            combs.append(curcomb.copy())
            return
        if i >= len(nums) or sum(curcomb) > target:
            return
        
        curcomb.append(nums[i])
        self.helper(i, combs, curcomb, nums, target)

        curcomb.pop()
        self.helper(i+1, combs, curcomb, nums, target)