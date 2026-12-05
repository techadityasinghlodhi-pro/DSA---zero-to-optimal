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