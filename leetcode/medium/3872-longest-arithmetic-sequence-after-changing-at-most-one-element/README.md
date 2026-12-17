# Longest Arithmetic Sequence After Changing At Most One Element

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an integer array `nums`.

A subarray is **arithmetic** if the difference between consecutive elements in the subarray is constant.

You can replace **at most one** element in `nums` with any **integer**. Then, you select an arithmetic subarray from `nums`.

Return an integer denoting the **maximum** length of the arithmetic subarray you can select.

 

Original
Python
 **Example 1:** 

 **Input:** nums = [9,7,5,10,1]

 **Output:** 5

 **Explanation:** 

- Replace `nums[3] = 10` with 3. The array becomes `[9, 7, 5, 3, 1]`.
- Select the subarray `[ **9, 7, 5, 3, 1** ]`, which is arithmetic because consecutive elements have a common difference of -2.

 **Example 2:** 

 **Input:** nums = [1,2,6,7]

 **Output:** 3

 **Explanation:** 

- Replace `nums[0] = 1` with -2. The array becomes `[-2, 2, 6, 7]`.
- Select the subarray `[ **-2, 2, 6**, 7]`, which is arithmetic because consecutive elements have a common difference of 4.

 

 **Constraints:** 

- `4 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Solution

**Language:** Python  
**Runtime:** 1601 ms  
**Memory:** 28.4 MB (beats 50.00%)  
**Submitted:** 2026-12-17T19:47:38.933Z  

```py
class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        left_len = [1] * n
        for i in range(1, n):
            if i == 1:
                left_len[i] = 2
            else:
                if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                    left_len[i] = left_len[i - 1] + 1
                else:
                    left_len[i] = 2

        right_len = [1] * n
        for i in range(n - 2, -1, -1):
            if i == n - 2:
                right_len[i] = 2
            else:
                if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                    right_len[i] = right_len[i + 1] + 1
                else:
                    right_len[i] = 2

        ans = max(max(left_len), max(right_len))

        for i in range(n):
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)

            if i < n - 1:
                ans = max(ans, right_len[i + 1] + 1)

            if 0 < i < n - 1:
                diff_left = nums[i - 1] - nums[i - 2] if i >= 2 else None
                diff_right = nums[i + 2] - nums[i + 1] if i + 2 < n else None
                total_span = nums[i + 1] - nums[i - 1]

                if total_span % 2 == 0:
                    d = total_span // 2
                    ok_left = (diff_left is None) or (diff_left == d)
                    ok_right = (diff_right is None) or (diff_right == d)

                    if ok_left and ok_right:
                        ans = max(ans, left_len[i - 1] + 1 + right_len[i + 1])
                    elif ok_left:
                        ans = max(ans, left_len[i - 1] + 2)
                    elif ok_right:
                        ans = max(ans, 2 + right_len[i + 1])

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/)