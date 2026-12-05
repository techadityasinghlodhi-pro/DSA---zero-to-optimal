class Solution(object):
    def decryptMessage(self, s):
        ans = []

        for token in s.split():
            word, key = token.split('#')
            shift = int(key) % 26

            rev  = ""
            for i in word:
                rev += chr((ord(i) - ord('a') - shift ) % 26 + ord('a'))
            ans.append(rev)

        return " ".join(ans)