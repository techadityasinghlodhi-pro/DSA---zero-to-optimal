# Traffic Signal Color

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer `timer` representing the remaining time (in seconds) on a traffic signal.

The signal follows these rules:

- If `timer == 0`, the signal is `"Green"`
- If `timer == 30`, the signal is `"Orange"`
- If `30 < timer <= 90`, the signal is `"Red"`

Return the current state of the signal. If none of the above conditions are met, return `"Invalid"`.

 

Original
Python
 **Example 1:** 

 **Input:** timer = 60

 **Output:** "Red"

 **Explanation:** 

Since `timer = 60`, and `30 < timer <= 90`, the answer is `"Red"`.

 **Example 2:** 

 **Input:** timer = 5

 **Output:** "Invalid"

 **Explanation:** 

Since `timer = 5`, it does not satisfy any of the given conditions, the answer is `"Invalid"`.

 

 **Constraints:** 

- `0 <= timer <= 1000`

## Solution

**Language:** Python  
**Runtime:** 2 ms (beats 20.55%)  
**Memory:** 12.1 MB (beats 47.26%)  
**Submitted:** 2026-12-27T09:00:12.207Z  

```py
class Solution(object):
    def trafficSignal(self, timer):
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer and timer <= 90:
            return "Red"
        else:
            return "Invalid"

```

---

[View on LeetCode](https://leetcode.com/problems/traffic-signal-color/)