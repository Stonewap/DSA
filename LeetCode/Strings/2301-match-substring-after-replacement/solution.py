class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()

            mp[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            flag = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if sub[j] not in mp or s[i + j] not in mp[sub[j]]:
                    flag = False
                    break

            if flag:
                return True

        return False