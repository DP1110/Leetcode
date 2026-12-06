class Solution:
    def validArrangement(self, pairs):
        adj = {}
        deg = {}
        for u, v in pairs:
            if u not in adj:
                adj[u] = []
            adj[u].append(v)
            deg[u] = deg.get(u, 0) + 1
            deg[v] = deg.get(v, 0) - 1

        start = pairs[0][0]
        for node in deg:
            if deg[node] == 1:
                start = node
                break

        stack = [start]
        path = []
        while stack:
            u = stack[-1]
            if u in adj and adj[u]:
                stack.append(adj[u].pop())
            else:
                path.append(stack.pop())
        path.reverse()

        res = []
        for i in range(len(path) - 1):
            res.append([path[i], path[i + 1]])
        return res