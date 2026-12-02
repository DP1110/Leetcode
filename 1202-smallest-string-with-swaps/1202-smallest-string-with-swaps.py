class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)
        par = list(range(n))

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        for a, b in pairs:
            ra, rb = find(a), find(b)
            if ra != rb:
                par[ra] = rb

        groups = {}
        for i in range(n):
            r = find(i)
            if r not in groups:
                groups[r] = []
            groups[r].append(i)

        res = list(s)
        for idxs in groups.values():
            chars = sorted(s[i] for i in idxs)
            for k in range(len(idxs)):
                res[idxs[k]] = chars[k]
        return "".join(res)