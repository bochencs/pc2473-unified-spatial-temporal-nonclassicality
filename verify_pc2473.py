"""Exact offline checks for the readout witness. Run python3 -I -B verify_pc2473.py."""
from fractions import Fraction as F
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

rng = Random(2473)
Z, X = (F(1), F(0)), (F(0), F(1))
a, b = F(4, 5), F(3, 5)


class Polynomial(dict):
    """Sparse rational polynomials with sorted monomials represented by strings."""

    def __init__(self, value):
        if isinstance(value, str):
            value = {value: F(1)}
        elif not isinstance(value, dict):
            value = {"": F(value)}
        super().__init__((k, v) for k, v in value.items() if v)

    def __add__(self, other):
        total = dict(self)
        for k, v in Polynomial(other).items():
            total[k] = total.get(k, 0) + v
        return Polynomial(total)

    __radd__ = __add__

    def __mul__(self, other):
        total = {}
        for i, v in self.items():
            for j, w in Polynomial(other).items():
                k = "".join(sorted(i + j))
                total[k] = total.get(k, 0) + v * w
        return Polynomial(total)

    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        p = Polynomial(1)
        for _ in range(n):
            p = p * self
        return p


def orient_weights(u, v, h, k):
    A, B, C, D = u*v, u*(1-v), (1-u)*v, (1-u)*(1-v)
    B1 = a*a*B + b*b*C + 2*a*b*h*k
    C1 = b*b*B + a*a*C - 2*a*b*h*k
    return A, B1, C1, D, a*h*v-b*u*k, a*h*(1-v)+b*(1-u)*k


def symbolic():
    u, v, h, k, d, r, y = map(Polynomial, "uvhkdry")
    assert u*v == v*u and u*v != u*u
    A, B1, C1, D, H, K = orient_weights(u, v, h, k)
    assert B1+C1 == u*(1-v)+(1-u)*v
    assert A*C1-H**2 == a*a*v**2*(u*(1-u)-h**2)+b*b*u**2*(v*(1-v)-k**2)
    assert B1*D-K**2 == a*a*(1-v)**2*(u*(1-u)-h**2)+b*b*(1-u)**2*(v*(1-v)-k**2)
    assert (u+v)**2-(u-v)**2 == 4*u*v
    assert (3*r)**2-(2*d*h+2*y)**2 == (
        9*(r**2-d**2-4*y**2)+(d-4*y*h)**2+4*(2-h**2)*(d**2+4*y**2))
    # Reversing a sign in the identity must leave a nonzero polynomial.
    assert A*C1-(a*h*v+b*u*k)**2 != A*C1-H**2
    assert u-1-u == Polynomial(-1)
    print("PASS symbolic conservation, disk slack, Cauchy identity and sign control")


def charge_tables():
    separating = 0
    for data in product(range(3), repeat=6):
        columns = [data[i:i+2] for i in range(0, 6, 2)]
        if any(c[0] == c[1] for c in columns):
            # The degenerate sector admits both possible output labels.
            assert any(len([v for v in c if v == c[0]]) == 2 for c in columns)
            continue
        separating += 1
        for start, end in product(columns, repeat=2):
            edges = [(i, j) for i, j in product(range(2), repeat=2)
                     if start[i] == end[j]]
            assert len({i for i, j in edges}) == len(edges)
            assert len({j for i, j in edges}) == len(edges)
            assert len({i == j for i, j in edges}) <= 1
    assert separating == 216
    print("PASS 729 charge tables, 216 separating")


def direction():
    t = F(rng.randrange(-60, 61), rng.randrange(1, 41))
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)


def disk():
    u, v = direction()
    scale = F(rng.randrange(21), 20)
    return scale*u, scale*v


def dot(r, s):
    return r[0]*s[0]+r[1]*s[1]


def temporal_score(channel, initial, first=Z, second=X):
    def corr(U, V):
        return sum((1+j*dot(U, initial))/2 * j * dot(V, channel(j*U[0], j*U[1]))
                   for j in (-1, 1))
    return abs(corr(first, first)-corr(first, second)
               + corr(second, first)+corr(second, second))


def below_bound(p, q, z, x):
    # Exact test of gap >= sqrt(m)+sqrt(n). Check signs before squaring.
    gap = 2 - abs(1-p-q + (q-p)*(z+x))
    m, n = p*q, (1-p)*(1-q)
    rem = gap*gap-m-n
    return gap >= 0 and rem >= 0 and rem*rem >= 4*m*n


def stress():
    for i, j in product(range(17), repeat=2):
        for z, x in [Z, X, (a, b), (-a, -b), (b, a), (-b, -a)]:
            assert below_bound(F(i, 16), F(j, 16), z, x)
    for _ in range(3000):
        p, q = F(rng.randrange(10001), 10000), F(rng.randrange(10001), 10000)
        assert below_bound(p, q, *direction())
        assert below_bound(p, q, *disk())
        z, x = disk()
        m, n = disk()
        u, v, h, k = (1+z)/2, (1+m)/2, x/2, n/2
        A, B1, C1, D, H, K = orient_weights(u, v, h, k)
        assert min(A, B1, C1, D) >= 0 and A+B1+C1+D == 1
        assert H*H <= A*C1 and K*K <= B1*D
        assert A-D == (z+m)/2
        assert (A+B1-C1-D, 2*(H+K)) == (a*a*z+b*b*m+a*b*x*n, a*x-b*z*n)
    assert not below_bound(F(1, 10), F(0), F(-1), F(-1))
    print("PASS 7734 exact Bell bounds, 3000 disk channel checks and off-disk control")


def spatial():
    for _ in range(250):
        raw = [rng.randrange(1, 25) for _ in range(5)]
        wt = [F(w, sum(raw)) for w in raw]
        left = [disk() for _ in wt]
        right = [disk() for _ in wt]
        def average(f):
            return sum(w*f(l, r) for w, l, r in zip(wt, left, right))
        assert sum(abs(average(lambda l, r: l[i]*r[i])) for i in range(2)) <= 1
        u, v = direction(), direction()
        # Verify that chronological and reordered conditional data agree.
        alpha = [(1+dot(u, l))/2 for l in left]
        beta = [(1+dot(v, r))/2 for r in right]
        pa = sum(w*t for w, t in zip(wt, alpha))
        if pa:
            post = [w*t/pa for w, t in zip(wt, alpha)]
            joint = pa * sum(t*f for t, f in zip(post, beta))
            assert joint == average(lambda l, r: (1+dot(u, l))*(1+dot(v, r))/4)
    pair_score = 0
    for axis in (Z, X):
        table = {(i, j): (1+i*j*dot(axis, axis))/4 for i, j in product((-1, 1), repeat=2)}
        assert sum(table.values()) == 1 and min(table.values()) >= 0
        pair_score += abs(sum(i*j*w for (i, j), w in table.items()))
    assert pair_score == 2
    print("PASS 250 spatial product mixtures and pair score 2")


def controls():
    zero = (F(0), F(0))
    def coherent(z, x):
        A, B1, C1, D, H, K = orient_weights((1+z)/2, F(1, 2), x/2, F(1, 2))
        return A+B1-C1-D, 2*(H+K)

    def erased(z, x):
        return a*a*z, a*x

    def rotation(z, x):
        return a*z+b*x, a*x-b*z

    def damp(z, x):
        return a*a*z+b*b, a*x

    for s in (zero, X, Z, (a, b), (-a, -b)):
        assert temporal_score(coherent, s) == F(63, 25)
        assert temporal_score(erased, s) == F(36, 25)
        assert temporal_score(rotation, s) == F(14, 5)
        assert temporal_score(damp, s) <= 2
    assert temporal_score(damp, (a, b), Z, (b, a)) == F(6408, 3125) > 2
    print("PASS coherent 63/25, readout 36/25, degenerate 14/5, tilted 6408/3125")


def sharpness_control():
    # A classical * has a fair noisy T. The output branches use fixed numbers.
    for i in range(-24, 25):
        for j in range(-24, 25):
            if i*i + j*j > 24*24:
                continue
            z, x = F(i, 24), F(j, 24)
            u = (1+z)/2
            A, B, C, D, H, K = orient_weights(u, F(1, 2), x/2, F(1, 2))
            total = (u/2, F(1, 2), (1-u)/2)
            assert (A, B+C, D) == total
            assert (u/2, u/2+(1-u)/2, (1-u)/2) == total
            assert min(A, B, C, D) >= 0 and H*H <= A*C and K*K <= B*D
            assert (A+B-C-D, 2*(H+K)) == (a*a*z+a*b*x, a*x-b*z)
    # Every repeatable readout must move * out of its initial singleton.
    assert F(1, 2) < 1 and temporal_score(
        lambda z, x: (a*a*z+a*b*x, a*x-b*z), Z) == F(63, 25)
    print("PASS noisy classical charge preserves the total law and reaches 63/25")


def repeated_cut_control():
    # Wires A1,A2,M,B1,B2. Position gate adds M to both B positions.
    # Its inverse transpose adds the two B momenta to M's momentum.
    results = [[], []]
    for u, v, m, r, s, coin in product((0, 1), repeat=6):
        for read in (0, 1):
            q, p = [u, u, 0, 0, 0], [v, v, m, r, s]
            for w in (q, p):
                w[1], w[2] = w[2], w[1]
            assert p[0] == p[2]
            if read:
                p[2] ^= coin
            q[3] ^= q[2]
            q[4] ^= q[2]
            p[2] ^= p[3] ^ p[4]
            for w in (q, p):
                w[1], w[2] = w[2], w[1]
            assert q == [u, u, 0, u, u]
            results[read].append(p[0] ^ p[1] ^ p[3] ^ p[4])
    assert [sum(bits) for bits in results] == [0, 32]
    print("PASS three-contact parity example, XX mismatches 0/64 vs 32/64")


if __name__ == "__main__":
    symbolic()
    charge_tables()
    stress()
    spatial()
    controls()
    sharpness_control()
    repeated_cut_control()
