import itertools

P = list(itertools.product(range(3), repeat=2))
ROOT = {0: (1, 0), 1: (0, 1), 2: (-1, -1)}   # omega^j as a + b*omega

def norm_sq(a, b):
    return a*a - a*b + b*b
def spectrum(f):            # f: dict point -> F_3
    out = []
    for u in P:
        h = [0, 0, 0]
        for x in P:
            h[(f[x] - u[0]*x[0] - u[1]*x[1]) % 3] += 1
        out.append(norm_sq(h[0]-h[2], h[1]-h[2]))
    return sorted(out)

POW3 = {3**e for e in range(1, 5)}
cls, profiles = set(), set()
for vals in itertools.product(range(3), repeat=9):
    s = spectrum(dict(zip(P, vals)))
    nonzero = set(s) - {0}
    if 0 in s and len(nonzero) >= 2 and nonzero <= POW3:
        cls.add(vals)
        profiles.add(tuple(s.count(v) for v in sorted(set(s))))

f0 = {(x, y): (x + 2*y*y)**2 % 3 for x, y in P} # (x + y^2/2)^2
GL = [M for M in itertools.product(range(3), repeat=4)
      if (M[0]*M[3] - M[1]*M[2]) % 3]
orbit = set()
for a in (1, 2):
    for M in GL:
        for b in P:
            for c in P:
                 for d in range(3):
                     orbit.add(tuple(
                         (a*f0[((M[0]*x + M[1]*y + b[0]) % 3,
                                (M[2]*x + M[3]*y + b[1]) % 3)]
                          + c[0]*x + c[1]*y + d) % 3 for x, y in P))
print("multi-plateaued functions:", len(cls), "profiles:", profiles)
print("EA-orbit of (x+2y^2)^2:", len(orbit))
print("single EA-class:", orbit == cls)
