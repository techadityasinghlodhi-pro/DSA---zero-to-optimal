from collections import defaultdict


class Solution:

  def smallestStringWithSwaps(self, s, pairs):
    n = len(s)
    parent = list(range(n))
    rank = [0] * n

    def find(x):
      while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
      return x

    def union(x, y):
      rx, ry = find(x), find(y)
      if rx == ry:
        return
      if rank[rx] < rank[ry]:
        parent[rx] = ry
      elif rank[rx] > rank[ry]:
        parent[ry] = rx
      else:
        parent[ry] = rx
        rank[rx] += 1

    for a, b in pairs:
      union(a, b)

    components = defaultdict(list)
    for i in range(n):
      components[find(i)].append(i)

    res = list(s)
    for indices in components.values():
      chars = sorted(res[i] for i in indices)
      for idx, ch in zip(indices, chars):
        res[idx] = ch

    return "".join(res)