class Solution:

  def subArrayRanges(self, nums):
    n = len(nums)

    def sum_subarray_max():
      stack = []
      total = 0
      for i in range(n + 1):
        cur = nums[i] if i < n else float("inf")
        while stack and nums[stack[-1]] <= cur:
          mid = stack.pop()
          left = mid - stack[-1] if stack else mid + 1
          right = i - mid
          total += nums[mid] * left * right
        stack.append(i)
      return total

    def sum_subarray_min():
      stack = []
      total = 0
      for i in range(n + 1):
        cur = nums[i] if i < n else float("-inf")
        while stack and nums[stack[-1]] >= cur:
          mid = stack.pop()
          left = mid - stack[-1] if stack else mid + 1
          right = i - mid
          total += nums[mid] * left * right
        stack.append(i)
      return total

    return sum_subarray_max() - sum_subarray_min()