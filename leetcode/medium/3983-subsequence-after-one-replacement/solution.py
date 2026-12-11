class Solution:

  def canMakeSubsequence(self, s, t) :
    n, m = len(s), len(t)

    pref = [-1] * (n + 1)
    pref[0] = 0
    j = 0
    for i in range(n):
      while j < m and t[j] != s[i]:
        j += 1
      if j == m:
        break
      j += 1
      pref[i + 1] = j

    if pref[n] != -1:
      return True

    suf = [-1] * (n + 1)
    suf[n] = m
    j = m - 1
    for i in range(n - 1, -1, -1):
      while j >= 0 and t[j] != s[i]:
        j -= 1
      if j < 0:
        break
      suf[i] = j
      j -= 1

    for k in range(n):
      if pref[k] != -1 and suf[k + 1] != -1 and pref[k] < suf[k + 1]:
        return True

    return False