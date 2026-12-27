"""Checks in an uncoupled magnetic basis; no recoupling coefficients needed."""

from itertools import combinations
from functools import cache
import sympy as s
from stretched import a, weights


@cache
def basis(h, n, d):
    return list(v for v in combinations(range(h + 1), n) if sum(v) == d)


def flip(b):
    if len(set(b)) != len(b):
        return 0
    return (-1) ** sum(i > j for i, j in combinations(b, 2))


def lift(h, n, d):
    V = basis(h, n, d)
    W = basis(h, n, d - 1)
    out = s.zeros(len(W), len(V))
    for j, u in enumerate(V):
        for k, b in enumerate(u):
            if b and (b - 1) not in u:
                out[W.index(u[:k] + (b - 1,) + u[k + 1 :]), j] = b
    return out


@cache
def block(h, d, ell):
    V = basis(h, 2, d)

    def lower(d):
        return lift(h, 2, 2 * h - d)

    # C=M(M+1)+J_- J_+, reflecting deficits preserves lexicographic order for pairs.
    C = a(h - d) * s.eye(len(V)) + lower(d - 1) * lift(h, 2, d)
    W = s.eye(len(V))
    for k in range(abs(h - d) + (h - d) % 2, h, 2):
        if k != ell:
            W = W * (C - a(k) * s.eye(len(V))) / (a(ell) - a(k))
    return W if ell >= abs(h - d) else s.zeros(len(V))


def op(h, n, d, ell):
    V = basis(h, n, d)
    operator = s.zeros(len(V))
    for col, u in enumerate(V):
        for i, j in combinations(range(n), 2):
            t = u[i] + u[j]
            pairs = basis(h, 2, t)
            w = block(h, t, ell)[:, pairs.index((u[i], u[j]))]
            for r, (b, c) in enumerate(pairs):
                z = list(u)
                z[i] = b
                z[j] = c
                sg = flip(z)
                if sg:
                    operator[V.index(tuple(sorted(z))), col] += sg * w[r]
    return operator


def sector(h, n, d):
    B = s.Matrix.hstack(*lift(h, n, d).nullspace())
    proj = (B.T * B).inv() * B.T
    mats = []
    for ell in range(0, h, 2):
        M = op(h, n, d, ell) * B
        W = proj * M
        assert B * W == M
        mats.append(W)
    total_spin = s.Rational(n * h, 2) - d
    assert sum(
        (a(ell) * m for ell, m in zip(range(0, h, 2), mats)), s.zeros(B.cols)
    ) == (a(total_spin) + n * (n - 2) * a(s.Rational(h, 2))) * s.eye(B.cols)
    return mats


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for h in [7, 9, 11, 13, 15]:
        M = sector(h, 3, h)
        F = sector(h, 4, 2 * h)
        assert len(F) == len(M)
        assert all(m.rank() <= 1 for m in M)
        for shift in [2, 7, 13]:

            def combine(A):
                return sum(
                    ((i + shift) ** 3 * m for i, m in enumerate(A)), s.zeros(A[0].rows)
                )

            assert (2 * combine(M)).charpoly() == combine(F).charpoly()
        for n in [3, 4]:
            high = sector(h, n, n * (n - 1) // 2)
            assert [m[0, 0] for m in high[::-1][: n - 1]] == weights(s.Integer(h), n)[
                : n - 1
            ]
        print(
            "2j =",
            h,
            "multiplicity",
            M[0].rows,
            "singlet spectra and stretched counts OK",
        )
