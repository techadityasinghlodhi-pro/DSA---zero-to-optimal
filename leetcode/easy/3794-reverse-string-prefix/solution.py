class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        ans = ""
        for i in range(k):
            ans = s[i] + ans
        return ans+s[k:]