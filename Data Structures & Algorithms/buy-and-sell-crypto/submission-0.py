class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # L starts at 0
        # R starts at 1
        # if R < L, L move to R, else R move right by 1, always update result
        L, R = 0,1
        result = 0
        while R < len(prices):
            if prices[R] < prices[L]:
                L = R
            else:
                result = max(result, prices[R] - prices[L])
            R += 1
        return result