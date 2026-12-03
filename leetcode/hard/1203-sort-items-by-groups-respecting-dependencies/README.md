# Sort Items by Groups Respecting Dependencies

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

There are `n` items each belonging to zero or one of `m` groups where `group[i]` is the group that the `i`-th item belongs to and it's equal to `-1` if the `i`-th item belongs to no group. The items and the groups are zero indexed. A group can have no item belonging to it.

Return a sorted list of the items such that:

- The items that belong to the same group are next to each other in the sorted list.
- There are some relations between these items where beforeItems[i] is a list containing all the items that should come before the i-th item in the sorted array (to the left of the i-th item).

Return any solution if there is more than one solution and return an  **empty list**  if there is no solution.

 

Original
Python
 **Example 1:** 

```
Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3,6],[],[],[]]
Output: [6,3,4,1,5,2,0,7]

```

 **Example 2:** 

```
Input: n = 8, m = 2, group = [-1,-1,1,0,0,1,0,-1], beforeItems = [[],[6],[5],[6],[3],[],[4],[]]
Output: []
Explanation: This is the same as example 1 except that 4 needs to be before 6 in the sorted list.

```

 

 **Constraints:** 

- 1 <= m <= n <= 3 * 104
- group.length == beforeItems.length == n
- -1 <= group[i] <= m - 1
- 0 <= beforeItems[i].length <= n - 1
- 0 <= beforeItems[i][j] <= n - 1
- i != beforeItems[i][j]
- beforeItems[i] does not contain duplicates elements.

## Solution

**Language:** Python  
**Runtime:** 136 ms (beats 21.43%)  
**Memory:** 37.2 MB (beats 7.14%)  
**Submitted:** 2026-12-03T17:51:24.789Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/)