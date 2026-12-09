class Solution:

  def matchReplacement(self, s, sub, mappings):
    n, m = len(s), len(sub)
    if m > n:
      return False

    allowed = [[False] * 128 for _ in range(128)]
    for ch in range(128):
      allowed[ch][ch] = True

    for old_c, new_c in mappings:
      allowed[ord(old_c)][ord(new_c)] = True

    s_codes = [ord(c) for c in s]
    sub_codes = [ord(c) for c in sub]

    for start in range(n - m + 1):
      if all(allowed[sub_codes[k]][s_codes[start + k]] for k in range(m)):
        return True

    return False