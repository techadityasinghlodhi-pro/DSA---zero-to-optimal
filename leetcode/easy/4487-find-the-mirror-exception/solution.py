class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        num = set(nums)
       
        for i in nums:
            rev_num = int(str(i)[::-1])
            if rev_num not in num:
                return i
        return -1