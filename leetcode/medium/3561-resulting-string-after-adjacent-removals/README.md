# Resulting String After Adjacent Removals

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given a string `s` consisting of lowercase English letters.

You  **must**  repeatedly perform the following operation while the string `s` has  **at least**  two  **consecutive** characters:

- Remove the leftmost pair of adjacent characters in the string that are consecutive in the alphabet, in either order (e.g., 'a' and 'b', or 'b' and 'a').
- Shift the remaining characters to the left to fill the gap.

Return the resulting string after no more operations can be performed.

 **Note:**  Consider the alphabet as circular, thus `'a'` and `'z'` are consecutive.

 

Original
Python3
 **Example 1:** 

 **Input:**  s = "abc"

 **Output:**  "c"

 **Explanation:** 

- Remove "ab" from the string, leaving "c" as the remaining string.
- No further operations are possible. Thus, the resulting string after all possible removals is "c".

 **Example 2:** 

 **Input:**  s = "adcb"

 **Output:**  ""

 **Explanation:** 

- Remove "dc" from the string, leaving "ab" as the remaining string.
- Remove "ab" from the string, leaving "" as the remaining string.
- No further operations are possible. Thus, the resulting string after all possible removals is "".

 **Example 3:** 

 **Input:**  s = "zadb"

 **Output:**  "db"

 **Explanation:** 

- Remove "za" from the string, leaving "db" as the remaining string.
- No further operations are possible. Thus, the resulting string after all possible removals is "db".

 

 **Constraints:** 

- 1 <= s.length <= 105
- s consists only of lowercase English letters.

## Solution

**Language:** Python  
**Runtime:** 646 ms (beats 33.89%)  
**Memory:** 21.4 MB (beats 13.22%)  
**Submitted:** 2026-12-05T17:18:47.402Z  

```py
class Solution:
    def resultingString(self, s: str) -> str:
        if len(s) <= 1:
            return s

        ans = [s[0]]
        for i in range(1, len(s)):
            if len(ans) == 0:
                ans.append(s[i])
            elif abs(ord(s[i])-ord(ans[-1])) in (1,25):
                ans.pop()
            else:
                ans.append(s[i])

        return "".join(ans)
```

---

[View on LeetCode](https://leetcode.com/problems/resulting-string-after-adjacent-removals/)