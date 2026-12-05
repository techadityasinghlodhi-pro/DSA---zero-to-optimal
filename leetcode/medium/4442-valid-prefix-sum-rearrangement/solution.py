class Solution(object):
    def rearrangeArray(self, nums, k):
        total = sum(nums)
        if total == k:
            return []
        if total < k:
            return nums

        pre = 0
        first_idx = -1

        for i, x in enumerate(nums):
            pre += x
            if pre == k:
                first_idx  = i
                break
        if first_idx == -1:
            return nums

        for rev in (False, True):
            arr = sorted(nums, reverse = rev)
            curr = 0
            for i in range(len(arr)):
                curr += arr[i]
                if curr == k:
                    for j in range(i+1,len(arr)):
                        if arr[j] != arr[i]:
                            curr = curr - arr[i] + arr[j]
                            arr[i], arr[j] = arr[j], arr[i]
                            break
                    else:
                        break
            else:
                return arr
        return []
                                                    


        
        # if sum(nums) == k:
        #     return []

        # s = 0
        # for i in nums:
        #     s+= i
        #     if s == k:
        #         break
        # else:
        #     return nums
        
        # nums.sort()
        # total = 0
        # rev = False
        # i = 0
        # while i < len(nums):
        #     total = total + nums[i]
        #     if total == k:
        #         swap = False
        #         for j in range(i + 1, len(nums)):
        #             if nums[j] != nums[i]:
        #                 total = total - nums[i] + nums[j]
        #                 nums[i],nums[j] = nums[j],nums[i]
        #                 swap = True
        #                 break
        #         if not swap:
        #             if rev:
        #                 return []
        #             nums.sort(reverse = True)
        #             rev = True
        #             total = 0
        #             i = 0
        #             continue
        #     i += 1

                
        # return nums