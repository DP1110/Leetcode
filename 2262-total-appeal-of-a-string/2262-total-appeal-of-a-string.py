class Solution:
    def appealSum(self, s):
        n = len(s)
        last = {}
        total = 0
        for i in range(n):
            ch = s[i]
            total += (i - last.get(ch, -1)) * (n - i)
            last[ch] = i
        return total