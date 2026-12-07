class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        i = 0
        hamsters = list(hamsters)
        count = 0

        while i < n:
            if hamsters[i] == "H":

                if i > 0 and hamsters[i-1] == "B":
                    i += 1
                    continue

                elif i+1 < n and hamsters[i+1] == ".":
                    hamsters[i+1] = "B"
                    count += 1

                elif i > 0 and hamsters[i-1] == ".":
                    hamsters[i-1] = "B"
                    count += 1

                else:
                    return -1

            i += 1

        return count