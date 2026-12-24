# Bulb Switcher

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

There are `n` bulbs that are initially off. You first turn on all the bulbs, then you turn off every second bulb.

On the third round, you toggle every third bulb (turning on if it's off or turning off if it's on). For the `ith` round, you toggle every `i` bulb. For the `nth` round, you only toggle the last bulb.

Return *the number of bulbs that are on after `n` rounds*.

 

Original
Python
 **Example 1:** 

```
Input: n = 3
Output: 1
Explanation: At first, the three bulbs are [off, off, off].
After the first round, the three bulbs are [on, on, on].
After the second round, the three bulbs are [on, off, on].
After the third round, the three bulbs are [on, off, off]. 
So you should return 1 because there is only one bulb is on.
```

 **Example 2:** 

```
Input: n = 0
Output: 0

```

 **Example 3:** 

```
Input: n = 1
Output: 1

```

 

 **Constraints:** 

- `0 <= n <= 109`

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12.3 MB (beats 18.89%)  
**Submitted:** 2026-12-24T20:13:06.598Z  

```py

class Solution(object):
    def bulbSwitch(self, n):
        if n <= 0:
            return 0
        low, high = 1, n
        ans = 0
        while low <= high:
            mid = (low + high) // 2
            if mid * mid <= n:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans

        
```

---

[View on LeetCode](https://leetcode.com/problems/bulb-switcher/)