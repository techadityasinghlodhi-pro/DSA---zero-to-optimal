# Valid Arrangement of Pairs

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

You are given a  **0-indexed**  2D integer array `pairs` where `pairs[i] = [starti, endi]`. An arrangement of `pairs` is  **valid**  if for every index `i` where `1 <= i < pairs.length`, we have `endi-1 == starti`.

Return  ***any**  valid arrangement of *`pairs`.

 **Note:**  The inputs will be generated such that there exists a valid arrangement of `pairs`.

 

Original
Python
 **Example 1:** 

```
Input: pairs = [[5,1],[4,5],[11,9],[9,4]]
Output: [[11,9],[9,4],[4,5],[5,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 9 == 9 = start1 
end1 = 4 == 4 = start2
end2 = 5 == 5 = start3

```

 **Example 2:** 

```
Input: pairs = [[1,3],[3,2],[2,1]]
Output: [[1,3],[3,2],[2,1]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 3 == 3 = start1
end1 = 2 == 2 = start2
The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid.

```

 **Example 3:** 

```
Input: pairs = [[1,2],[1,3],[2,1]]
Output: [[1,2],[2,1],[1,3]]
Explanation:
This is a valid arrangement since endi-1 always equals starti.
end0 = 2 == 2 = start1
end1 = 1 == 1 = start2

```

 

 **Constraints:** 

- 1 <= pairs.length <= 105
- pairs[i].length == 2
- 0 <= starti, endi <= 109
- starti != endi
- No two pairs are exactly the same.
- There exists a valid arrangement of pairs.

## Solution

**Language:** Python  
**Runtime:** 833 ms (beats 15.38%)  
**Memory:** 82.6 MB (beats 38.46%)  
**Submitted:** 2026-12-06T10:31:27.955Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/valid-arrangement-of-pairs/)