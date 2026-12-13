#!/usr/bin/env python3
"""
Signed PQ lattice -- Test A (population theorem) and Test B (explicit vector lattice).

Everything here is exact: coordinates are stored as (x, y) with x a Fraction and
y a Fraction multiple of sqrt(3), so no floating point enters any identity.

Geometry
--------
Lattice points  P(i, j) = (i + j/2,  j * sqrt(3)/2).
UP   cell (i, j): vertices P(i,j), P(i+1,j), P(i,j+1)          apex up
DOWN cell (i, j): vertices P(i+1,j), P(i,j+1), P(i+1,j+1)      apex down
A level-n equilateral triangle holds UP cells with i+j <= n-1 and DOWN cells
with i+j <= n-2.

Run:  python3 pq_lattice.py
"""
from fractions import Fraction as F
from collections import Counter
import random

UP, DOWN = +1, -1
HALF = F(1, 2)


# ---------------------------------------------------------------- geometry --
def P(i, j):
    """Lattice point as (x, y/sqrt3), both exact."""
    return (F(i) + F(j, 2), F(j, 2))


def vertices(cell):
    s, i, j = cell
    if s == UP:
        return [P(i, j), P(i + 1, j), P(i, j + 1)]          # CCW
    return [P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)]      # CCW


def edges(cell):
    """Undirected edge ids of a cell: (kind, i, j) keyed on the UP cell owning it."""
    s, i, j = cell
    if s == UP:
        return [("h", i, j), ("l", i, j), ("r", i, j)]
    return [("h", i, j + 1), ("r", i, j), ("l", i + 1, j)]


def triangle(n):
    cells = [(UP, i, j) for j in range(n) for i in range(n - j)]
    cells += [(DOWN, i, j) for j in range(n - 1) for i in range(n - 1 - j)]
    return cells


def rhombus(n):
    return [(s, i, j) for s in (UP, DOWN) for i in range(n) for j in range(n)]


def hexagon(n):
    """Regular hexagon of side n, cut from a level-3n triangle by removing its corners."""
    out = []
    for c in triangle(3 * n):
        # integer coords (i, j, 3n-i-j) of every vertex must all be <= 2n
        ok = True
        for (x, y) in vertices(c):
            j = int(2 * y)
            i = int(x - F(j, 2))
            if max(i, j, 3 * n - i - j) > 2 * n:
                ok = False
        if ok:
            out.append(c)
    return out


def vadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def vsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def vscale(k, a):
    return (k * a[0], k * a[1])


def norm2(a):
    """|a|^2, remembering the y slot is in units of sqrt(3)."""
    return a[0] ** 2 + 3 * a[1] ** 2


ZERO = (F(0), F(0))


# ------------------------------------------------------------ vector rules --
def height_vector(cell):
    """Rule H: one vector per cell, from the midpoint of its base to its apex."""
    return (F(0), cell[0] * HALF)            # (0, +-sqrt3/2)


def normals_vector(cell):
    """Rule S: sum of the three inward edge-normal (apothem-direction) vectors."""
    vs = vertices(cell)
    c = vscale(F(1, 3), vadd(vadd(vs[0], vs[1]), vs[2]))
    tot = ZERO
    for k in range(3):
        mid = vscale(HALF, vadd(vs[k], vs[(k + 1) % 3]))
        tot = vadd(tot, vsub(c, mid))
    return tot


def circulation_chain(cells, chirality):
    """Rule OMEGA: each cell contributes a closed directed loop around its sides.
    chirality(cell) = +1 (CCW) or -1 (CW).  Returns net traversal count per
    directed edge after cancellation of opposite traversals."""
    net = Counter()
    for c in cells:
        vs = vertices(c)
        ch = chirality(c)
        for k in range(3):
            a, b = vs[k], vs[(k + 1) % 3]
            if ch < 0:
                a, b = b, a
            if net[(b, a)] > 0:
                net[(b, a)] -= 1
            else:
                net[(a, b)] += 1
    return +net                                # drop zeros


# ------------------------------------------------------------- observables --
def census(cells):
    D = sum(1 for c in cells if c[0] == UP)
    C = sum(1 for c in cells if c[0] == DOWN)
    return D, C


def boundary_split(cells):
    """Boundary edges, split by the orientation of the cell that owns them."""
    owner = {}
    count = Counter()
    for c in cells:
        for e in edges(c):
            count[e] += 1
            owner[e] = c[0]
    b_up = sum(1 for e, k in count.items() if k == 1 and owner[e] == UP)
    b_dn = sum(1 for e, k in count.items() if k == 1 and owner[e] == DOWN)
    return b_up, b_dn


def resultant(cells, rule):
    tot = ZERO
    for c in cells:
        tot = vadd(tot, rule(c))
    return tot


# ------------------------------------------------------------------- tests --
def test_A(nmax=40):
    for n in range(1, nmax + 1):
        D, C = census(triangle(n))
        assert D == n * (n + 1) // 2 and C == n * (n - 1) // 2
        assert D + C == n * n and D - C == n
        if n > 1:
            D0, C0 = census(triangle(n - 1))
            assert (D + C) - (D0 + C0) == 2 * n - 1
    return nmax


def test_B(nmax=40):
    rows = []
    for n in range(1, nmax + 1):
        cells = triangle(n)
        # Rule H: single height vector per cell
        RH = resultant(cells, height_vector)
        assert RH == (F(0), F(n, 2))                 # = n * (0, sqrt3/2): the level-n height
        assert norm2(RH) == F(3 * n * n, 4)
        # Rule S: threefold-symmetric vectors -> every cell is individually null
        assert all(normals_vector(c) == ZERO for c in cells)
        # Rule OMEGA, uniform chirality: interior cancels, perimeter survives
        uni = circulation_chain(cells, lambda c: +1)
        assert sum(uni.values()) == 3 * n and max(uni.values()) == 1
        # Rule OMEGA, chirality tied to orientation: nothing cancels
        alt = circulation_chain(cells, lambda c: c[0])
        assert sum(alt.values()) == 3 * n * n
        rows.append((n, n * n, n, 3 * n, 3 * n * n))
    return rows


def test_boundary_theorem(trials=2000, seed=1):
    """For ANY set of cells:  D - C = (B_up - B_down) / 3."""
    rng = random.Random(seed)
    for _ in range(trials):
        pool = triangle(rng.randint(2, 9))
        cells = rng.sample(pool, rng.randint(1, len(pool)))
        D, C = census(cells)
        bu, bd = boundary_split(cells)
        assert 3 * (D - C) == bu - bd
    return trials


def shape_control(n):
    out = {}
    for name, cells in (("triangle", triangle(n)), ("rhombus", rhombus(n)), ("hexagon", hexagon(n))):
        D, C = census(cells)
        bu, bd = boundary_split(cells)
        RH = resultant(cells, height_vector)
        out[name] = (D + C, D - C, bu, bd, RH)
    return out


def random_sign_control(n, trials=4000, seed=2):
    """If orientation signs were assigned at random, |R| would be ~sqrt(N) only on average."""
    rng = random.Random(seed)
    N = n * n
    acc = 0
    for _ in range(trials):
        r = sum(rng.choice((1, -1)) for _ in range(N))
        acc += r * r
    return (acc / trials) ** 0.5


if __name__ == "__main__":
    print("Test A  population theorem      : PASS for n = 1..%d" % test_A())
    rows = test_B()
    print("Test B  explicit vector lattice : PASS for n = 1..%d" % len(rows))
    print("Boundary theorem D-C=(B_up-B_dn)/3 : PASS on %d random cell sets" % test_boundary_theorem())
    print()
    print("  n    N=n^2  |R_H|/h   uniform-OMEGA   signed-OMEGA")
    for n, N, R, pu, pa in rows[:12]:
        print("%3d  %6d  %6d  %14d  %13d" % (n, N, R, pu, pa))
    print("  (h = sqrt(3)/2 = height of one PQ cell; R_H is exactly the height vector of the level-n triangle)")
    print()
    print("Shape control at n = 6   (N, D-C, B_up, B_down, R_H in units (1, sqrt3))")
    for k, v in shape_control(6).items():
        print("  %-9s N=%4d  D-C=%3d  B_up=%3d  B_dn=%3d  R_H=(%s, %s)" % (k, v[0], v[1], v[2], v[3], v[4][0], v[4][1]))
    print()
    print("Random-sign control (rms |R| over random +-1 assignment, vs exact lattice R = n)")
    for n in (4, 8, 16):
        print("  n=%2d  N=%4d  lattice R=%2d   random rms=%.2f" % (n, n * n, n, random_sign_control(n)))
