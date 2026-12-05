class Solution(object):
    def rearrangeArray(self, nums, k):
        if sum(nums) == k:
            return []

        s = 0
        for i in nums:
            s+= i
            if s == k:
                break
        else:
            return nums
            
        
        nums.sort()
        total = 0

        for i in range(len(nums)):
            total = total + nums[i]
            if total == k:
                swap = False
                for j in range(i + 1, len(nums)):
                    if nums[j] != nums[i]:
                        total -= nums[i]
                        nums[i],nums[j] = nums[j],nums[i]
                        total += nums[i]
                        swap = True
                        break
                if not swap:
                    return []

                
        return nums