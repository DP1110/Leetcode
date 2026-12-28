class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 2)
        for i in range(n):
            v = lights[i]
            if v > 0:
                lo = max(0, i - v)
                hi = min(n - 1, i + v)
                diff[lo] += 1
                diff[hi + 1] -= 1

        covered = [False] * n
        cur = 0
        for p in range(n):
            cur += diff[p]
            covered[p] = cur > 0

        res = 0
        p = 0
        while p < n:
            if covered[p]:
                p += 1
            else:
                res += 1
                p += 3
        return res