class Solution:

  def maxProfit(self, n, edges, score):
    prereq = [0] * n
    for u, v in edges:
      prereq[v] |= 1 << u

    size = 1 << n
    popcount = [0] * size
    for mask in range(1, size):
      popcount[mask] = popcount[mask >> 1] + (mask & 1)

    NEG_INF = -(10**18)
    dp = [NEG_INF] * size
    dp[0] = 0

    for mask in range(size):
      cur_dp = dp[mask]
      if cur_dp == NEG_INF:
        continue
      pos = popcount[mask] + 1
      for v in range(n):
        bit = 1 << v
        if (mask & bit) == 0 and (prereq[v] & mask) == prereq[v]:
          nxt = mask | bit
          cand = cur_dp + score[v] * pos
          if cand > dp[nxt]:
            dp[nxt] = cand

    return dp[size - 1]