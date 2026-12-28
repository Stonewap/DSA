class Solution(object):
    def minLights(self, lights):
        n = len(lights)

        diff = [0] * (n + 1)

        # Mark existing bulb coverage
        for i in range(n):
            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right + 1] -= 1

        count = 0
        coverage = 0
        i = 0

        while i < n:
            coverage += diff[i]

            if coverage > 0:
                i += 1
            else:
                count += 1

                # Additional bulb covers i, i+1, i+2
                if i + 1 < n:
                    bulb = i + 1
                else:
                    bulb = i

                left = max(0, bulb - 1)
                right = min(n - 1, bulb + 1)

                # Update coverage immediately
                if left <= i <= right:
                    coverage += 1

                diff[right + 1] -= 1
                i += 1

        return count