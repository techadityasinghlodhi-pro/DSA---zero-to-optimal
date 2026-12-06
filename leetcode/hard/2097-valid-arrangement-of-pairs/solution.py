from collections import defaultdict


class Solution:

  def validArrangement(self, pairs):
    graph = defaultdict(list)
    out_deg = defaultdict(int)
    in_deg = defaultdict(int)

    for u, v in pairs:
      graph[u].append(v)
      out_deg[u] += 1
      in_deg[v] += 1

    start = pairs[0][0]
    for u in out_deg:
      if out_deg[u] - in_deg[u] == 1:
        start = u
        break

    stack = [start]
    path = []

    while stack:
      curr = stack[-1]
      if graph[curr]:
        nxt = graph[curr].pop()
        stack.append(nxt)
      else:
        path.append(stack.pop())

    path.reverse()
    return [[path[i], path[i + 1]] for i in range(len(path) - 1)]