class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1d, s2d = {}, {}
        for c in s1:
            s1d[c] = s1d.get(c,0) + 1
        l = 0
        for r in range(len(s2)):
            s2d[s2[r]] = s2d.get(s2[r],0) + 1
            if r-l+1>len(s1):
                s2d[s2[l]] -= 1
                if not s2d[s2[l]]: del s2d[s2[l]]
                l += 1
            if s1d == s2d:
                return True
        return False