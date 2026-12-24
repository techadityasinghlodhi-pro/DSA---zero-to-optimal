
class Solution(object):
    def bulbSwitch(self, n):
        if n <= 0:
            return 0
        low, high = 1, n
        ans = 0
        while low <= high:
            mid = (low + high) // 2
            if mid * mid <= n:
                ans = mid
                low = mid + 1
            else:
                high = mid - 1
        return ans

        