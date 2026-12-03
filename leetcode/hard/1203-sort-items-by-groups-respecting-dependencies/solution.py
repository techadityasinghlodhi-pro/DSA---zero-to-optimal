from collections import defaultdict, deque


class Solution(object):

  def sortItems(self, n, m, group, beforeItems):
    """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
    next_group_id = m
    for i in range(n):
      if group[i] == -1:
        group[i] = next_group_id
        next_group_id += 1

    total_groups = next_group_id

    item_adj = defaultdict(list)
    item_indeg = [0] * n

    group_adj = defaultdict(set)
    group_indeg = [0] * total_groups

    for curr in range(n):
      g_curr = group[curr]
      for prev in beforeItems[curr]:
        item_adj[prev].append(curr)
        item_indeg[curr] += 1

        g_prev = group[prev]
        if g_prev != g_curr and g_curr not in group_adj[g_prev]:
          group_adj[g_prev].add(g_curr)
          group_indeg[g_curr] += 1

    def topo_sort(nodes, adj, indeg):
      q = deque([u for u in range(nodes) if indeg[u] == 0])
      order = []
      while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
          indeg[v] -= 1
          if indeg[v] == 0:
            q.append(v)
      return order if len(order) == nodes else []

    sorted_groups = topo_sort(total_groups, group_adj, group_indeg)
    if not sorted_groups:
      return []

    sorted_items = topo_sort(n, item_adj, item_indeg)
    if len(sorted_items) != n:
      return []

    grouped_items = defaultdict(list)
    for item in sorted_items:
      grouped_items[group[item]].append(item)

    result = []
    for g in sorted_groups:
      result.extend(grouped_items[g])

    return result