class Solution(object):
    def replaceDigits(self, s):
        ans = list(s)
        for i in range(1,len(ans),2):
            ans[i] = chr(ord(ans[i-1]) + int(ans[i]))
        return "".join(ans)