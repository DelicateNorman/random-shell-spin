"""Compare the tridiagonal formula with exact squared Wigner overlaps."""

import sympy as s
from sympy.physics.wigner import wigner_6j
from stretched import a


def moments(j, k, T):
    lo = abs(T - k)
    hi = min(2 * j, T + k)
    labels = list(range(int(lo), int(hi) + 1))
    unit = 0
    for ell in labels:

        def beta(r):
            if not lo < r <= hi:
                return 0
            return (
                ((2 * j + 1) ** 2 - r * r)
                * ((T + k + 1) ** 2 - r * r)
                * (r * r - (T - k) ** 2)
                / (4 * (4 * r * r - 1))
            )

        d = (a(T) + a(k) + 2 * a(j) - a(ell)) / 2
        q = []
        for b in [abs(j - k) + v for v in range(int(2 * min(j, k)) + 1)]:
            if abs(b - j) <= T <= b + j:
                w = (2 * ell + 1) * (2 * b + 1) * wigner_6j(j, j, ell, k, T, b) ** 2
                assert w * (2 * j + 1) * (2 * T + 1) <= (2 * ell + 1) * (2 * b + 1)
                q.append((w, a(b)))
        assert sum(p for p, r in q) == 1
        assert sum(p * r for p, r in q) == d
        assert sum(p * (r - d) ** 2 for p, r in q) == beta(ell) + beta(ell + 1)
        unit += len(q)
    return unit


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for h in [5, 9, 13]:
        j = s.Rational(h, 2)
        for k in [j, 2 * j - 1, 2 * j - 3]:
            start = abs(k - int(k))
            total = sum(
                moments(j, k, start + t) for t in range(int(2 * j + k - start) + 1)
            )
            print("j,k =", j, k, "squared overlaps checked", total)
