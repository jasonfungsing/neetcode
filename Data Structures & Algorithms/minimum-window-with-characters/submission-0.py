class Solution:
    def minWindow(self, s: str, t: str) -> str:
        tdict = {}
        for c in t:
            tdict[c] = tdict.get(c, 0) + 1
        l= 0
        wdict = {}
        formed = 0
        bestl,bestr = 0,0
        best_len = float('inf')
        for r in range(len(s)):
            c = s[r]
            wdict[c] = wdict.get(c, 0) + 1
            if c in tdict and wdict[c] == tdict[c]:
                formed += 1
            while len(tdict) == formed:
                if r-l + 1 < best_len:
                    bestr = r
                    bestl = l
                    best_len = r-l+1
                left = s[l]
                wdict[left] -= 1
                if left in tdict and wdict[left]< tdict[left]:
                    formed -=1
                l += 1
        if best_len != float('inf'):
            return s[bestl:bestr+1]
        else:
            return ""