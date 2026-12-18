class Solution:
    def minimumCost(self, nums , cost, k ):
        n = len(nums)

        # Step 1: Calculate prefix sums
        S = [0] * (n + 1)
        C = [0] * (n + 1)

        for i in range(n):
            S[i + 1] = S[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        # Step 2: Initialize DP
        dp = [float('inf')] * (n + 1)
        dp[0] = 0

        # Step 3: Try every possible ending position
        for i in range(1, n + 1):

            # Step 4: Try every possible starting position
            for j in range(i):

                current = (
                    dp[j]
                    + S[i] * (C[i] - C[j])
                    + k * (C[n] - C[j])
                )

                dp[i] = min(dp[i], current)

        return dp[n]