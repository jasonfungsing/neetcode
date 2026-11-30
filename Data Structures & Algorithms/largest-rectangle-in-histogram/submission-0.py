class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        s = [] # (index, height)
        maxh = 0
        for i, h in enumerate(heights):
            start = i
            while s and s[-1][1] >h:
                index, height = s.pop()
                maxh = max(maxh, height*(i-index))
                start = index
            s.append((start,h))
        
        for i, h in s[::-1]:
            maxh = max(maxh, h * (len(heights)-i))
        
        return maxh
