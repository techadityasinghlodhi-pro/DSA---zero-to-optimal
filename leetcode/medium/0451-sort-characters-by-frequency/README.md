# Sort Characters By Frequency

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given a string `s`, sort it in  **decreasing order**  based on the  **frequency**  of the characters. The  **frequency**  of a character is the number of times it appears in the string.

Return  *the sorted string*. If there are multiple answers, return  *any of them*.

 

Original
Python
 **Example 1:** 

```
Input: s = "tree"
Output: "eert"
Explanation: 'e' appears twice while 'r' and 't' both appear once.
So 'e' must appear before both 'r' and 't'. Therefore "eetr" is also a valid answer.

```

 **Example 2:** 

```
Input: s = "cccaaa"
Output: "aaaccc"
Explanation: Both 'c' and 'a' appear three times, so both "cccaaa" and "aaaccc" are valid answers.
Note that "cacaca" is incorrect, as the same characters must be together.

```

 **Example 3:** 

```
Input: s = "Aabb"
Output: "bbAa"
Explanation: "bbaA" is also a valid answer, but "Aabb" is incorrect.
Note that 'A' and 'a' are treated as two different characters.

```

 

 **Constraints:** 

- 1 <= s.length <= 5 * 105
- s consists of uppercase and lowercase English letters and digits.

## Solution

**Language:** Python  
**Runtime:** 99 ms (beats 5.90%)  
**Memory:** 29.7 MB (beats 7.52%)  
**Submitted:** 2026-12-11T16:31:15.355Z  

```py
class Solution(object):
    def frequencySort(self, s):
        freq = {}
        arr = []
        for i in s:
            if i in freq:
                freq[i] +=1
            else:
                freq[i] = 1
            arr.append(i)
            
        arr.sort(key = lambda x: (-freq[x],x))
        return "".join(arr)
```

---

[View on LeetCode](https://leetcode.com/problems/sort-characters-by-frequency/)