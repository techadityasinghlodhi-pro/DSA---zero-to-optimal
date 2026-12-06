class Solution(object):
    def minOperations(self, nums):
        dict = {}
        def find(x):
            dict.setdefault(x,x)
            while dict[x] != x:
                dict[x] = dict[dict[x]]
                x = dict[x]
            return x

        for i in range(len(nums)//2):
            a,b, = nums[i], nums[-1-i]
            if a != b:
                dict[find(a)] = find(b)

        groups = {}

        for i in range(len(nums)//2):
            a,b = nums[i], nums[-1-i]
            if a != b:
                groups.setdefault(find(a),set()).update([a,b])

        return sum(len(n)-1 for n in groups.values())