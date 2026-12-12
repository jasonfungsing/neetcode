class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l, r = 1, max(piles)

        while l <= r:
            mid = (l + r) // 2
            t = self.helper(mid, piles)
            if t > h:
                l = mid + 1
            else:
                r = mid - 1
        return l


    def helper(self, v: int, piles: list[int]) -> int:
        total = 0
        for p in piles:
            total += -(-p//v)
        return total