class Solution(object):
    def frequencySort(self, nums):
        freq = {}
        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        nums.sort(key=lambda x: (-freq[x],x),reverse = True)
        return nums