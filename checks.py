"""Algebraic checks: recoupling, endpoint gaps, oscillator blocks and costs."""

import sympy as s
from math import comb
from fractions import Fraction as F


def jacobi():
    j, k, total_spin, ell = s.symbols("j k total_spin ell")

    def a(x):
        return x * (x + 1)

    c = a(total_spin) + a(k) + 2 * a(j)
    d = (c - a(ell)) / 2

    def b(u):
        return (
            ((2 * j + 1) ** 2 - u**2)
            * ((total_spin + k + 1) ** 2 - u**2)
            * (u**2 - (total_spin - k) ** 2)
            / (4 * (4 * u**2 - 1))
        )

    assert (
        s.factor(
            (4 * ell - 2) * b(ell)
            - (4 * ell + 6) * b(ell + 1)
            - 4 * a(ell) * d
            - 2 * d**2
            + 2 * c * d
            + 2 * (a(j) - a(k)) * (a(total_spin) - a(j))
        )
        == 0
    )
    # Leading endpoint gaps for the equal-spin matrix
    u0 = (total_spin - j) ** 2
    for u1 in [(j + total_spin) ** 2, 4 * j * j]:
        print(
            "gaps",
            [
                s.factor(total_spin**2 + 3 * j * j - y - 2 * z)
                for y, z in [(u0, u0), (u1, u1), (u0, u1)]
            ],
        )
    print(
        "spectator",
        [
            s.factor(total_spin**2 + k**2 + 2 * j * j - y - 2 * (k + j) ** 2)
            for y in [(total_spin - k) ** 2, 4 * j * j]
        ],
    )


def exchange(n, labels):
    # Relative-coordinate monomials x^i y^(n-i). Remove sqrt(3) by a basis change.
    def entry(ell, m):
        total = 0
        for u in range(min(m, ell) + 1):
            if ell - u > n - m:
                continue
            total += (
                comb(m, u)
                * comb(n - m, ell - u)
                * (-1) ** (n - m - ell + u)
                * 3 ** (m - u)
            )
        return s.Rational(total, 2**n)

    return s.Matrix([[entry(ell, m) for m in labels] for ell in labels])


def edge():
    w = [232, 112, 40]
    for n in range(3, 81):
        labels = [i for i in (1, 3, 5) if i <= n]
        g = s.eye(len(labels)) - 2 * exchange(n, labels)
        if n <= 5:
            print(n, "counts", list(g.diagonal()))
        T = g * s.diag(*w[: len(labels)]) / 531
        if n == 3:
            assert T.trace() == s.Rational(606, 531)
        elif n == 4:
            assert g.is_zero_matrix
        else:
            z = s.Rational(89 if n == 5 else 71, 100)
            # Similar by positive diagonal to a symmetric matrix.
            for i in range(1, len(labels) + 1):
                assert (z * s.eye(len(labels)) - T)[:i, :i].det() > 0
        if n >= 5:
            assert g[0, 0] <= s.Rational(27, 16)
    # Crude bound on normalized oscillator exchange entries from degree 80.
    assert 2**80 > 1000 * 6 * 3**5 * 80**5
    assert F(81, 80) ** 5 < 2
    print("edge inequalities checked through deficit 80")


def costs():
    for p, a in [(1, [F(9, 4), F(3, 4)]), (2, [F(29, 8), F(7, 4), F(5, 8)])]:
        v = sum(x * x for x in a)
        print("variance", v, "cost", p * p / v, "weights", [p * x / v for x in a])
    # 0.89 and 0.71 below line from (3,1.15) to (d,0.71), d>=8.
    assert F(115, 100) - F(44, 100) * F(2, 5) > F(89, 100)
    assert F(71, 100) + F(44, 100) * F(8, 15) < F(95, 100)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    jacobi()
    edge()
    costs()
