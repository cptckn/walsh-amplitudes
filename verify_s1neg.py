import itertools
import numpy as np

# a + b*omega in Z[omega] is stored as the integer pair (a, b).
ROOT = np.array([(1, 0), (0, 1), (-1, -1)])        # omega^0, ^1, ^2
XP = list(itertools.product(range(3), repeat=2))   # x' = (x2, x3)
DOT = np.array([[(u[0]*x[0] + u[1]*x[1]) % 3 for x in XP]
                for u in XP])

def nsq(a, b):
    return a*a - a*b + b*b

def colsum(col, c):      # sum over x1 of omega^(f(x1,x') - c*x1)
    return ROOT[[(col[t] - c*t) % 3 for t in range(3)]].sum(axis=0)
def plane(G):            # u' -> sum_{x'} G[x'] omega^(-u'.x')
    out = []
    for u in range(9):
        a = b = 0
        for x, g in G.items():
            r = ROOT[(-DOT[u, x]) % 3]
            a += g[0]*r[0] - g[1]*r[1]
            b += g[0]*r[1] + g[1]*r[0] - g[1]*r[1]
        out.append((a, b))
    return out

cols = list(itertools.product(range(3), repeat=3))
pools = {"A": (2, [c for c in cols if len(set(c)) == 3]),
         "B": (3, [c for c in cols if len(set(c)) == 2])}
VALID0 = [0, 27, 81, 243]        # admissible |W|^2 on the plane u1 = 0
survivors, checked, found = {"A": 0, "B": 0}, 0, 0
for case, (cnt, pool) in pools.items():
    for pos in itertools.combinations(range(9), cnt):
        rest = [i for i in range(9) if i not in pos]
        V = np.array(list(itertools.product(range(3),
                                             repeat=len(rest))))
        E = (V[:, :, None] - DOT[:, rest].T[None, :, :]) % 3
        h = [(E == j).sum(axis=1) for j in range(3)]
        A0, B0 = 3*(h[0] - h[2]), 3*(h[1] - h[2]) # constant columns
        for choice in itertools.product(pool, repeat=cnt):
            G = {c: {p: colsum(ch, c) for p, ch in zip(pos, choice)}
                 for c in (0, 1, 2)}
            if any(nsq(*w) != 9 for c in (1, 2) for w in plane(G[c])):
                continue
            survivors[case] += 1
            W1 = plane(G[0])
            A = A0 + np.array([w[0] for w in W1])
            B = B0 + np.array([w[1] for w in W1])
            N = A*A - A*B + B*B                      # exact |W(0,u')|^2
            good = (np.isin(N, VALID0).all(axis=1)
                    & (N == 0).any(axis=1))
            checked += len(V)
            found += int(good.sum())
print("nonconstant-column configurations:", survivors)
print("functions checked:", checked, " with s1 = -1:", found)
