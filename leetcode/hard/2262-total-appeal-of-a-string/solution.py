class Solution(object):
    def appealSum(self, s):
        last_pos = {}
        cur = 0
        total = 0

        for i, ch in enumerate(s):
            prev = last_pos.get(ch, -1)
            cur += i - prev
            total += cur
            last_pos[ch] = i

        return total