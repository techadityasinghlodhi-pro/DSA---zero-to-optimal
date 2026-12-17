class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)
        if n <= 2:
            return n

        left_len = [1] * n
        for i in range(1, n):
            if i == 1:
                left_len[i] = 2
            else:
                if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                    left_len[i] = left_len[i - 1] + 1
                else:
                    left_len[i] = 2

        right_len = [1] * n
        for i in range(n - 2, -1, -1):
            if i == n - 2:
                right_len[i] = 2
            else:
                if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                    right_len[i] = right_len[i + 1] + 1
                else:
                    right_len[i] = 2

        ans = max(max(left_len), max(right_len))

        for i in range(n):
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)

            if i < n - 1:
                ans = max(ans, right_len[i + 1] + 1)

            if 0 < i < n - 1:
                diff_left = nums[i - 1] - nums[i - 2] if i >= 2 else None
                diff_right = nums[i + 2] - nums[i + 1] if i + 2 < n else None
                total_span = nums[i + 1] - nums[i - 1]

                if total_span % 2 == 0:
                    d = total_span // 2
                    ok_left = (diff_left is None) or (diff_left == d)
                    ok_right = (diff_right is None) or (diff_right == d)

                    if ok_left and ok_right:
                        ans = max(ans, left_len[i - 1] + 1 + right_len[i + 1])
                    elif ok_left:
                        ans = max(ans, left_len[i - 1] + 2)
                    elif ok_right:
                        ans = max(ans, 2 + right_len[i + 1])

        return ans