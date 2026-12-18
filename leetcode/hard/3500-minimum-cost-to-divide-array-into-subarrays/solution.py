class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        P = [0] * (n + 1)
        C = [0] * (n + 1)
        for i in range(n):
            P[i + 1] = P[i] + nums[i]
            C[i + 1] = C[i] + cost[i]

        total_cost = C[n]
        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        for i in range(1, n + 1):
            p_i = P[i]
            c_i = C[i]
            best = dp[i]
            for j in range(i):
                val = dp[j] + p_i * (c_i - C[j]) + k * (total_cost - C[j])
                if val < best:
                    best = val
            dp[i] = best

        return int(dp[n])