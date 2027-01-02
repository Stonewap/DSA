class Solution:
    def secondHighest(self, s):
        digits = set()

        for ch in s:
            if ch >= '0' and ch <= '9':
                digits.add(int(ch))

        digits = sorted(digits, reverse=True)

        if len(digits) < 2:
            return -1

        return digits[1]