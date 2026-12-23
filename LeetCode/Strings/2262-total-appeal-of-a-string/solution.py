class Solution(object):
    def appealSum(self, s):
        total = 0
        last = {}
        n = len(s)

        for i in range(n):
            ch = s[i]
            prev = last.get(ch, -1)

            total += (i - prev) * (n - i)

            last[ch] = i

        return total