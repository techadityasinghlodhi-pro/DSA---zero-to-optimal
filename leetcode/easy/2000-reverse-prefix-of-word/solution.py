class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        ans = ""
        idx = 0
        find = False
        for i in word:
            idx +=1
            ans = i + ans
            if i == ch:
                find = True
                break
        if find:
            return ans + word[idx:]
        else:
            return word