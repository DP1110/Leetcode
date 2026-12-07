class Solution:
    def minimumBuckets(self, hamsters):
        s = list(hamsters)
        n = len(s)
        res = 0
        for i in range(n):
            if s[i] != 'H':
                continue
            if i > 0 and s[i - 1] == 'B':
                continue
            if i + 1 < n and s[i + 1] == '.':
                s[i + 1] = 'B'
                res += 1
            elif i > 0 and s[i - 1] == '.':
                s[i - 1] = 'B'
                res += 1
            else:
                return -1
        return res