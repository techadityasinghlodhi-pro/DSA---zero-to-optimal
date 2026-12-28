class Solution:

  def minLights(self, lights):
    n = len(lights)
    diff = [0] * (n + 1)

    for i, v in enumerate(lights):
      if v > 0:
        left = max(0, i - v)
        right = min(n - 1, i + v)
        diff[left] += 1
        diff[right + 1] -= 1

    covered = [False] * n
    cur = 0
    for i in range(n):
      cur += diff[i]
      if cur > 0:
        covered[i] = True

    added = 0
    i = 0
    while i < n:
      if covered[i]:
        i += 1
        continue
      added += 1
      i += 3

    return added