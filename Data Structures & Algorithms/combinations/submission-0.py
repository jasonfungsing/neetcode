class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        combs, curcomb = [],[]
        self.helper(1, combs, curcomb, n, k)
        return combs


    def helper(self, i, combs, curcomb, n , k):
        if len(curcomb) == k:
            combs.append(curcomb.copy())
            return
        if i > n:
            return
        
        # with i
        curcomb.append(i)
        self.helper(i+1, combs, curcomb, n, k)

        # without i
        curcomb.pop()
        self.helper(i+1, combs, curcomb, n, k)

        