class Solution(object):
    def maxProduct(self, nums):
        max1 = 0
        max2 = 0
        for i in nums:
            if abs(i) > max1:
                max2 = max1
                max1 = abs(i)
            elif abs(i) > max2:
                max2 = abs(i)
        ans = max1 * max2 * 100000
        return ans