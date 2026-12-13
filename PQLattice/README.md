# PQLattice — executable signed triangular lattice

`python3 pq_lattice.py` (standard library only, exact rational arithmetic).

## What is tested

| Test | Statement | Status |
|---|---|---|
| A | Level-n triangle: D = n(n+1)/2, C = n(n−1)/2, N = n², shell = 2n−1, D−C = n | passes, n = 1…40 (and is an algebraic identity) |
| B-H | One height vector per cell (base→apex): resultant = n·h, exactly the height vector of the level-n triangle | passes |
| B-S | Threefold-symmetric vectors per cell (three edge normals): every cell sums to zero, resultant = 0 | passes |
| B-Ω uniform | Same chirality on every cell: interior sides cancel, only the 3n perimeter sides survive | passes |
| B-Ω signed | Chirality tied to orientation: nothing cancels, 3n² side traversals | passes |
| Boundary theorem | For **any** set of cells, D − C = (B↑ − B↓)/3, where B↑/B↓ count boundary sides owned by up/down cells | passes on 2000 random cell sets |

## What Test B establishes — and what it does not

1. **The vector resultant n is not independent of the count.** Under rule H every
   cell carries ±h along one axis, so Σ = (D − C)·h. It reproduces n because it is
   the same sum. Under the equally natural rule S the resultant is zero. The
   geometry alone does not select the rule; that choice is a physical postulate.
2. **The imbalance is a boundary quantity.** D − C = (B↑ − B↓)/3 for any region.
   The triangle gives n because all 3n boundary sides belong to up cells. A rhombus
   or hexagon cut from the same lattice gives exactly 0. So "R = n" is a property of
   the triangular boundary, not of the lattice interior.
3. **R = √N is an identity here (n = √n²), not a statistical result.** Random ±1
   signs give rms |R| ≈ √N as well, so the √N scaling alone cannot distinguish the
   ordered lattice from an unordered one; the exactness and the fixed direction can.
4. **Uniform Ω gives a second, independent linear law:** perimeter 3n against area n².
   This is discrete Stokes and holds for any region shape (with its own perimeter).

## Consequence for the programme

The PQ Physical Correspondence Hypothesis now needs two explicit inputs before
Test C: (i) which per-cell vector rule is physical (H, S, Ω or other), and (ii) why
the physical field region is triangular, since the linear resultant vanishes for
centrally symmetric regions.
