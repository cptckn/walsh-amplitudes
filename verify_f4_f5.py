import itertools
from collections import Counter

ROOT = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}   # omega^j as a + b*omega

def norm_sq(a, b):
    return a*a - a*b + b*b

def F5(x1, x2, x3, x4, x5):            # F_5 for p = 3
    if x5 == 0 and x4 == 0:
        v = x2*x2 if x3 == 0 else x1 + (x3 - 1)*x2
    elif x5 == 0 and x4 == 1:
        v = x3*x3 + x1 - x2
    elif x5 == 0:
        v = 2*x1 + x4*x3
    elif x5 == 1:
        v = x4*x4 + 2*x1 + x2
    else:
        v = 2*x1 + 2*x2 + x5*x4
    return v % 3

def F4(x1, x2, x3, x4):
    return F5(x1, x2, x3, x4, 0)

def distribution(f, n):
    P = list(itertools.product(range(3), repeat=n))
    values = [f(*x) for x in P]
    out = Counter()
    for u in P:
        h = [0, 0, 0]
        for x, fx in zip(P, values):
            h[(fx - sum(a*b for a, b in zip(u, x))) % 3] += 1
        out[norm_sq(h[0] - h[2], h[1] - h[2])] += 1
    return dict(sorted(out.items()))

print("F4:", distribution(F4, 4))
print("F5:", distribution(F5, 5))
