# Sort Two Parts  Sorted

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer array  **arr[]**  where the two parts around a break point are individually sorted, merge them into a single sorted array.  The break point can be anywhere in the array, including at the beginning or end.

 **Examples:** 

```
Input: arr[] = [5, 4, 7, 10, 10, 12]
Output: [4, 5, 7, 10, 10, 12] 
Explanation: [5] and [4, 7, 10, 10, 12] are sorted in the original array. The overall sorted version is [4, 5, 7, 10, 10, 12].
```

```
Input: arr[] = [-4, 6, 9, -1, 3]
Output: [-4, -1, 3, 6, 9]
Explanation: [-4, 6, 9] and [-1, 3] are sorted in the original array. The overall sorted version is [-4, -1, 3, 6, 9].
```

```
Input: arr[] = [10, 20, 30]
Output: [10, 20, 30]
Explanation: One part is empty and the other part is whole array which is already sorted.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-01T18:52:11.797Z  

```py
class Solution:
    def mergeTwoParts(self, arr):
        return arr.sort()
        
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sort-the-half-sorted2157/1)