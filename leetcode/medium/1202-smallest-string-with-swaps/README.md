# Smallest String With Swaps

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given a string `s`, and an array of pairs of indices in the string `pairs` where `pairs[i] = [a, b]` indicates 2 indices(0-indexed) of the string.

You can swap the characters at any pair of indices in the given `pairs`  **any number of times**.

Return the lexicographically smallest string that `s` can be changed to after using the swaps.

 

Original
Python3
 **Example 1:** 

```
Input: s = "dcab", pairs = [[0,3],[1,2]]
Output: "bacd"
Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[1] and s[2], s = "bacd"

```

 **Example 2:** 

```
Input: s = "dcab", pairs = [[0,3],[1,2],[0,2]]
Output: "abcd"
Explaination: 
Swap s[0] and s[3], s = "bcad"
Swap s[0] and s[2], s = "acbd"
Swap s[1] and s[2], s = "abcd"
```

 **Example 3:** 

```
Input: s = "cba", pairs = [[0,1],[1,2]]
Output: "abc"
Explaination: 
Swap s[0] and s[1], s = "bca"
Swap s[1] and s[2], s = "bac"
Swap s[0] and s[1], s = "abc"

```

 

 **Constraints:** 

- 1 <= s.length <= 10^5
- 0 <= pairs.length <= 10^5
- 0 <= pairs[i][0], pairs[i][1] < s.length
- s only contains lower case English letters.

## Solution

**Language:** Python  
**Runtime:** 83 ms (beats 96.88%)  
**Memory:** 46.2 MB (beats 54.75%)  
**Submitted:** 2026-12-02T19:29:51.187Z  

```py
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
```

---

[View on LeetCode](https://leetcode.com/problems/smallest-string-with-swaps/)