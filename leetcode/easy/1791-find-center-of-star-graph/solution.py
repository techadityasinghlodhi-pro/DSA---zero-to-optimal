class Solution(object):
    def findCenter(self, edges):
        freq = {}
        for u, v in edges:
            freq[u] = freq.get(u, 0) + 1
            freq[v] = freq.get(v, 0) + 1
            if freq[u] > 1:
                return u
            if freq[v] > 1:
                return v