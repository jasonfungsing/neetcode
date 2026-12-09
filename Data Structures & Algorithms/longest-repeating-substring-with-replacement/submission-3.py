class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # top item + k >= R - L + 1
        l, r = 0, 0
        d = {}
        max_length = 0
        for r in range(len(s)):
            d[s[r]] = d.get(s[r], 0) + 1
            if max(d.values()) + k >= r-l+1:
                max_length = max(max_length, r-l + 1)
            else:
                d[s[l]] -= 1
                if not d[s[l]]: del d[s[l]]
                l += 1
        return max_length