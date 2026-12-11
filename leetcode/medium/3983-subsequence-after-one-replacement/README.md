# Subsequence After One Replacement

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given two strings `s` and `t` consisting of lowercase English letters.

You may choose  **at most**  one index in `s` and replace the character at that index with any lowercase English letter.

Return `true` if it is possible to make `s` a subsequence of `t`; otherwise, return `false`.

 

Original
Python
 **Example 1:** 

 **Input:**  s = "cat", t = "chat"

 **Output:**  true

 **Explanation:** 

- Replace s[1] from 'a' to 'h'. The resulting string is "cht".
- "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.

 **Example 2:** 

 **Input:**  s = "plane", t = "apple"

 **Output:**  false

 **Explanation:** 

- The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
- Even after replacing any one character in s, it is impossible to make s a subsequence of t.

 

 **Constraints:** 

- 1 <= s.length, t.length <= 105
- s and t consist only of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 414 ms (beats 50.00%)  
**Memory:** 23.1 MB (beats 40.00%)  
**Submitted:** 2026-12-11T18:09:33.084Z  

```py
class Solution:

  def canMakeSubsequence(self, s, t) :
    n, m = len(s), len(t)

    pref = [-1] * (n + 1)
    pref[0] = 0
    j = 0
    for i in range(n):
      while j < m and t[j] != s[i]:
        j += 1
      if j == m:
        break
      j += 1
      pref[i + 1] = j

    if pref[n] != -1:
      return True

    suf = [-1] * (n + 1)
    suf[n] = m
    j = m - 1
    for i in range(n - 1, -1, -1):
      while j >= 0 and t[j] != s[i]:
        j -= 1
      if j < 0:
        break
      suf[i] = j
      j -= 1

    for k in range(n):
      if pref[k] != -1 and suf[k + 1] != -1 and pref[k] < suf[k + 1]:
        return True

    return False
```

---

[View on LeetCode](https://leetcode.com/problems/subsequence-after-one-replacement/)