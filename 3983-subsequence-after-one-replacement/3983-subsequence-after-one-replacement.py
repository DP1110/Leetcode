class Solution:
    def canMakeSubsequence(self, s, t):
        m, n = len(s), len(t)
        INF = n + 5

        # pre[i]: next free index in t after greedily matching s[:i]
        pre = [INF] * (m + 1)
        pre[0] = 0
        p = 0
        for i in range(m):
            while p < n and t[p] != s[i]:
                p += 1
            if p == n:
                break
            p += 1
            pre[i + 1] = p

        if pre[m] != INF:
            return True

        # suf[i]: largest start in t so that s[i:] matches in t[suf[i]:]
        suf = [-1] * (m + 2)
        suf[m] = n
        p = n
        for i in range(m - 1, -1, -1):
            p -= 1
            while p >= 0 and t[p] != s[i]:
                p -= 1
            if p < 0:
                break
            suf[i] = p

        for i in range(m):
            if pre[i] != INF and suf[i + 1] != -1 and pre[i] < suf[i + 1]:
                return True
        return False