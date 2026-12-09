class Solution(object):
    def subsets(self, nums):
        ans = [[]]
        for num in nums:
            ans += [curr + [num] for curr in ans]
        return ans
            