class Solution(object):
    def toggleLightBulbs(self, bulbs):
        arr = [False] * 101
        for i in bulbs:
            arr[i] = not arr[i]
        ans = []
        for i in range(len(arr)):
            if arr[i]:
                ans.append(i)
        return ans if ans else []