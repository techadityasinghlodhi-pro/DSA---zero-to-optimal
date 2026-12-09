# Valid Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A phrase is a  **palindrome**  if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string `s`, return `true` *if it is a  **palindrome**, or* `false` *otherwise*.

 

Original
Python
 **Example 1:** 

```
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

```

 **Example 2:** 

```
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.

```

 **Example 3:** 

```
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.

```

 

 **Constraints:** 

- 1 <= s.length <= 2 * 105
- s consists only of printable ASCII characters.

## Solution

**Language:** Python  
**Runtime:** 17 ms (beats 52.48%)  
**Memory:** 12.5 MB (beats 78.47%)  
**Submitted:** 2026-12-09T11:46:33.487Z  

```py
class Solution(object):
    def isPalindrome(self, s):
        left = 0
        right = len(s)-1

        while left < right :
            while left < right and not s[right].isalnum():
                right -= 1
            while left < right and not s[left].isalnum():
                left += 1
            if s[right].lower() != s[left].lower():
                return False
            left +=1 
            right -=1
        return True
```

---

[View on LeetCode](https://leetcode.com/problems/valid-palindrome/)