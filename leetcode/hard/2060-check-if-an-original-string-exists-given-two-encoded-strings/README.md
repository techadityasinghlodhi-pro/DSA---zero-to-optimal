# Check if an Original String Exists Given Two Encoded Strings

![Difficulty](https://img.shields.io/badge/Difficulty-Hard-red)

## Problem

An original string, consisting of lowercase English letters, can be encoded by the following steps:

- Arbitrarily **split** it into a **sequence** of some number of **non-empty** substrings.
- Arbitrarily choose some elements (possibly none) of the sequence, and **replace** each with **its length** (as a numeric string).
- **Concatenate** the sequence as the encoded string.

For example, **one way** to encode an original string `"abcdefghijklmnop"` might be:

- Split it as a sequence: `["ab", "cdefghijklmn", "o", "p"]`.
- Choose the second and third elements to be replaced by their lengths, respectively. The sequence becomes `["ab", "12", "1", "p"]`.
- Concatenate the elements of the sequence to get the encoded string: `"ab121p"`.

Given two encoded strings `s1` and `s2`, consisting of lowercase English letters and digits `1-9` (inclusive), return `true` *if there exists an original string that could be encoded as **both*** `s1` *and* `s2` *. Otherwise, return* `false`.

 **Note** : The test cases are generated such that the number of consecutive digits in `s1` and `s2` does not exceed `3`.

 

Original
Python
 **Example 1:** 

```
Input: s1 = "internationalization", s2 = "i18n"
Output: true
Explanation: It is possible that "internationalization" was the original string.
- "internationalization" 
  -> Split: ["internationalization"]
  -> Do not replace any element
  -> Concatenate: "internationalization", which is s1.
- "internationalization"
  -> Split: ["i", "nternationalizatio", "n"]
  -> Replace: ["i", "18", "n"]
  -> Concatenate: "i18n", which is s2

```

 **Example 2:** 

```
Input: s1 = "l123e", s2 = "44"
Output: true
Explanation: It is possible that "leetcode" was the original string.
- "leetcode" 
  -> Split: ["l", "e", "et", "cod", "e"]
  -> Replace: ["l", "1", "2", "3", "e"]
  -> Concatenate: "l123e", which is s1.
- "leetcode" 
  -> Split: ["leet", "code"]
  -> Replace: ["4", "4"]
  -> Concatenate: "44", which is s2.

```

 **Example 3:** 

```
Input: s1 = "a5b", s2 = "c5b"
Output: false
Explanation: It is impossible.
- The original string encoded as s1 must start with the letter 'a'.
- The original string encoded as s2 must start with the letter 'c'.

```

 

 **Constraints:** 

- `1 <= s1.length, s2.length <= 40`
- `s1` and `s2` consist of digits `1-9` (inclusive), and lowercase English letters only.
- The number of consecutive digits in `s1` and `s2` does not exceed `3`.

## Solution

**Language:** Python  
**Runtime:** 1295 ms (beats 100.00%)  
**Memory:** 44.8 MB (beats 77.78%)  
**Submitted:** 2026-12-21T20:16:49.800Z  

```py
class Solution:

  def possiblyEquals(self, s1, s2):
    n1, n2 = len(s1), len(s2)
    memo = {}

    def dfs(i, j, diff):
      if i == n1 and j == n2:
        return diff == 0

      state = (i, j, diff)
      if state in memo:
        return memo[state]

      if i < n1 and s1[i].isdigit():
        val = 0
        for k in range(i, n1):
          if not s1[k].isdigit():
            break
          val = val * 10 + int(s1[k])
          if dfs(k + 1, j, diff + val):
            memo[state] = True
            return True
        memo[state] = False
        return False

      if j < n2 and s2[j].isdigit():
        val = 0
        for k in range(j, n2):
          if not s2[k].isdigit():
            break
          val = val * 10 + int(s2[k])
          if dfs(i, k + 1, diff - val):
            memo[state] = True
            return True
        memo[state] = False
        return False

      if diff == 0:
        ans = i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)
      elif diff > 0:
        ans = j < n2 and dfs(i, j + 1, diff - 1)
      else:
        ans = i < n1 and dfs(i + 1, j, diff + 1)

      memo[state] = ans
      return ans

    return dfs(0, 0, 0)
```

---

[View on LeetCode](https://leetcode.com/problems/check-if-an-original-string-exists-given-two-encoded-strings/)