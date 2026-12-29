# I_A_W
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        ord_idx = sorted(range(n), key=score.__getitem__)
        node_id = [0] * n
        s = [0] * n
        for i, orig in enumerate(ord_idx):
            node_id[orig] = i
            s[i] = score[orig]

        above = [0] * n
        below = [0] * n
        deg = [0] * n
        adj: List[List[int]] = [[] for _ in range(n)]
        rev: List[List[int]] = [[] for _ in range(n)]

        for e in edges:
            u, v = node_id[e[0]], node_id[e[1]]
            above[v] |= 1 << u
            below[u] |= 1 << v
            adj[u].append(v)
            rev[v].append(u)
            deg[v] += 1

        topo: List[int] = []
        q = [i for i in range(n) if deg[i] == 0]

        while q:
            u = q.pop()
            topo.append(u)
            for v in adj[u]:
                above[v] |= above[u]
                deg[v] -= 1
                if deg[v] == 0:
                    q.append(v)

        for j in range(n - 1, -1, -1):
            v = topo[j]
            for u in rev[v]:
                below[u] |= below[v]

        for i in range(n):
            for j in range(i + 1, n):
                if above[i] == above[j] and below[i] == below[j]:
                    above[j] |= 1 << i

        dp = {(1 << n) - 1: 0}

        for pos in range(1, n + 1):
            ndp = {}
            for mask, profit in dp.items():
                bits = mask
                while bits:
                    bit = bits & -bits
                    bits ^= bit
                    i = bit.bit_length() - 1

                    if mask & above[i]:
                        continue

                    nxt = mask ^ bit
                    cand = profit + s[i] * pos
                    if nxt not in ndp or cand > ndp[nxt]:
                        ndp[nxt] = cand
            dp = ndp

        return dp.get(0, 0)