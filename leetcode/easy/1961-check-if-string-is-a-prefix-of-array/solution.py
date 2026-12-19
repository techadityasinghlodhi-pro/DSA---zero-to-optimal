class Solution(object):
    def isPrefixString(self, s, words):
        prefix = ""
        for w in words:
            prefix += w
            if prefix ==s:
                return True
            elif len(prefix) >= len(s):
                return False
        return False