from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        group = group[:]
        g = m
        for i in range(n):
            if group[i] == -1:
                group[i] = g
                g += 1

        def topo(size, adj, indeg):
            q = deque([v for v in range(size) if indeg[v] == 0])
            order = []
            while q:
                v = q.popleft()
                order.append(v)
                for w in adj[v]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        q.append(w)
            if len(order) == size:
                return order
            return None

        iadj = [[] for _ in range(n)]
        iin = [0] * n
        gadj = [[] for _ in range(g)]
        gin = [0] * g

        for i in range(n):
            for b in beforeItems[i]:
                iadj[b].append(i)
                iin[i] += 1
                if group[b] != group[i]:
                    gadj[group[b]].append(group[i])
                    gin[group[i]] += 1

        gorder = topo(g, gadj, gin)
        if gorder is None:
            return []
        iorder = topo(n, iadj, iin)
        if iorder is None:
            return []

        bucket = [[] for _ in range(g)]
        for v in iorder:
            bucket[group[v]].append(v)

        res = []
        for gr in gorder:
            res.extend(bucket[gr])
        return res
        