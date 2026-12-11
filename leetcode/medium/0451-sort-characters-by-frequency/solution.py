class Solution(object):
    def frequencySort(self, s):
        freq = {}
        arr = []
        for i in s:
            if i in freq:
                freq[i] +=1
            else:
                freq[i] = 1
            arr.append(i)
            
        arr.sort(key = lambda x: (-freq[x],x))
        return "".join(arr)