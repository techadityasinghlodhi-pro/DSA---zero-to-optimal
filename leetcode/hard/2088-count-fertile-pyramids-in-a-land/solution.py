class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])

        def count_directed(step):
            dp = [[0] * n for _ in range(m)]
            total = 0

            rows = range(m - 1, -1, -1) if step == 1 else range(m)
            for r in rows:
                nr = r + step
                for c in range(n):
                    if grid[r][c] == 0:
                        continue
                    if 0 <= nr < m:
                        left = dp[nr][c - 1] if c - 1 >= 0 else 0
                        mid = dp[nr][c]
                        right = dp[nr][c + 1] if c + 1 < n else 0
                        dp[r][c] = 1 + min(left, mid, right)
                    else:
                        dp[r][c] = 1

                    if dp[r][c] > 1:
                        total += dp[r][c] - 1

            return total

        return count_directed(1) + count_directed(-1)