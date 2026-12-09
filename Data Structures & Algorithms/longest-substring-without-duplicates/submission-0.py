class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r = 0,0
        result = 0
        hs = {}
        while r < len(s):
            if s[r] not in hs:
                hs[s[r]] = 1
                r += 1
                result = max(result, len(hs))
            else:
                hs[s[r]] += 1
                r += 1
                while len(hs) < r-l:
                    if hs[s[l]] == 1:
                        del hs[s[l]]
                    else:
                        hs[s[l]] -= 1
                    l += 1
                result = max(result, len(hs))
        return result

        