# Reverse String Prefix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given a string `s` and an integer `k`.

Reverse the first `k` characters of `s` and return the resulting string.

 

Original
Python3
 **Example 1:** 

 **Input:**  s = "abcd", k = 2

 **Output:**  "bacd"

 **Explanation:** ​​​​​​​

The first `k = 2` characters `"ab"` are reversed to `"ba"`. The final resulting string is `"bacd"`.

 **Example 2:** 

 **Input:**  s = "xyz", k = 3

 **Output:**  "zyx"

 **Explanation:** 

The first `k = 3` characters `"xyz"` are reversed to `"zyx"`. The final resulting string is `"zyx"`.

 **Example 3:** 

 **Input:**  s = "hey", k = 1

 **Output:**  "hey"

 **Explanation:** 

The first `k = 1` character `"h"` remains unchanged on reversal. The final resulting string is `"hey"`.

 

 **Constraints:** 

- 1 <= s.length <= 100
- s consists of lowercase English letters.
- 1 <= k <= s.length

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 45.99%)  
**Memory:** 19.2 MB (beats 65.41%)  
**Submitted:** 2026-12-01T16:58:00.253Z  

```py
class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        ans = ""
        for i in range(k):
            ans = s[i] + ans
        return ans+s[k:]
```

---

[View on LeetCode](https://leetcode.com/problems/reverse-string-prefix/)