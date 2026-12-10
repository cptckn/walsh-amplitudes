import itertools
from collections import Counter

points = list(itertools.product(range(3), repeat=3))

# The pair (a, b) represents a + b*omega in Z[omega],
# where omega^2 + omega + 1 = 0.

ROOT = {
    0: (1, 0),
    1: (0, 1),
    2: (-1, -1),
}


def add_pair(z, w):
    return (z[0] + w[0], z[1] + w[1])


def norm_sq(z):
    a, b = z
    return a*a - a*b + b*b


def f(x1, x2, x3):
    return (
        x2*x3
        + x2*x3**2
        + 2*x2**2
        + x1**2*x2*x3
    ) % 3


def dot(u, x):
    return sum(a*b for a, b in zip(u, x)) % 3


absW2 = []

for u in points:
    s = (0, 0)

    for x in points:
        exponent = (f(*x) - dot(u, x)) % 3
        s = add_pair(s, ROOT[exponent])

    absW2.append(norm_sq(s))


print(
    "distinct squared amplitudes:",
    sorted(set(absW2))
)

print(
    "multiplicities:",
    dict(sorted(Counter(absW2).items()))
)

# Expected:
# distinct squared amplitudes: [0, 27, 81, 243]
# multiplicities: {0: 12, 27: 12, 81: 2, 243: 1}
