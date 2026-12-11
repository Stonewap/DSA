class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        dp0 = 0
        dp1 = 0

        for ch in t:
            old0 = dp0
            old1 = dp1

            if old0 < n and s[old0] == ch:
                dp0 = old0 + 1

            if old1 < n and s[old1] == ch:
                dp1 = old1 + 1

            if old0 < n:
                dp1 = max(dp1, old0 + 1)

        return dp0 == n or dp1 == n