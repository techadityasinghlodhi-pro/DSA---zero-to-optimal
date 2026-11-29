class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        mod = 10**9 + 7
        if k>=  n :
            return pow(26,n,mod)
        remain = n -k
        ans = (pow(26,k,mod) * pow(25,remain,mod)) % mod
        return ans