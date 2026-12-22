class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = Counter(s)
        if len(freq) <=k :
            return 0
        counts = sorted(freq.values())
        deletion = 0
        remove = len(freq)-k
        for i in range(remove):
            deletion+=counts[i]
        return deletion