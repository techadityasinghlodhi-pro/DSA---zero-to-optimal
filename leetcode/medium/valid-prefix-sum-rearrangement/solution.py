class Solution(object):
    def rearrangeArray(self, nums, k):
        if sum(nums) == k:
            return []
        nums.sort()
        total = 0

        for i in range(len(nums)):
            total = total + nums[i]
            if total == k:
                for j in range(i + 1, len(nums)):
                    if nums[j] != nums[i]:
                        total -= nums[i]
                        nums[i],nums[j] = nums[j],nums[i]
                        total += nums[i]
                        break
                    else:
                        return []
        return nums