"""Independent stretched-state audit using rational spectral projectors."""

import sympy as s
from itertools import combinations


def a(ell):
    return ell * (ell + 1)


def weights(h, n):
    # h=2j. In a polynomial basis J_+ lowers the deficit r with coefficient r.
    total = [s.Integer(0)] * n
    for r, t in combinations(range(n), 2):
        d = r + t
        C = s.zeros(d + 1)
        for i in range(d + 1):
            k = d - i
            C[i, i] = 2 * a(h / 2) + (h - 2 * i) * (h - 2 * k) / 2
            if i:
                C[i - 1, i] = i * (h - k)
            if k:
                C[i + 1, i] = (h - i) * k
        for m in range(1, d + 1, 2):
            W = s.eye(d + 1)
            for b in range(d + 1):
                if b == m:
                    continue
                W = W * (C - a(h - b) * s.eye(d + 1)) / (a(h - m) - a(h - b))
            total[m // 2] += W[r, r] - W[r, t]
    return list(map(s.factor, total))


def oscillator(n):
    from math import comb

    q = [s.Integer(0)] * n
    for r, t in combinations(range(n), 2):
        d = r + t
        for m in range(1, d + 1, 2):
            c = sum((-1) ** (m - i) * comb(r, i) * comb(t, m - i) for i in range(m + 1))
            q[m // 2] += s.Rational(2 * c * c * comb(d, r), comb(d, m) * 2**d)
    return q


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    h = s.Symbol("h", positive=True)
    for n in [3, 4]:
        w = weights(h, n)[: n - 1]
        print(n, "exact weights", w)
        y = [s.limit(v, h, s.oo) for v in w]
        assert y == oscillator(n)[: n - 1]
        print(n, "limits", y)
        assert s.simplify(sum(w) - n * (n - 1) // 2) == 0
        assert (
            s.simplify(
                sum(v * a(h - 2 * i - 1) for i, v in enumerate(w))
                - a(n * h / 2 - n * (n - 1) // 2)
                - n * (n - 2) * a(h / 2)
            )
            == 0
        )
        print("energy variance limit", sum(v * v for v in y))
