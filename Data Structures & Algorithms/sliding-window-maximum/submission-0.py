class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        l,r = 0,0
        q = collections.deque() # store index
        result = []

        while r < len(nums):
            # pop small value from deque
            while q and nums[r] > nums[q[-1]]:
                q.pop()
            q.append(r) 
            
            if l > q[0]:
                q.popleft()
            
            if (r + 1) >=k:
                result.append(nums[q[0]])
                l += 1
            r += 1
        return result