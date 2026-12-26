class Solution(object):
    def toggleLightBulbs(self, bulbs):
        n = max(bulbs) +1
        arr = [False] * n
        for i in bulbs:
            arr[i] = not arr[i]
        ans = []
        for i in range(n):
            if arr[i]:
                ans.append(i)
        return ans if ans else []