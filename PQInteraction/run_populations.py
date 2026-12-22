#!/usr/bin/env python3
"""Reproduces the numbers in PQ_INTERACTION.md.

usage: run_populations.py [pairs|uniform|rhombic]   (no argument: all parts)
"""
import itertools
import sys
import numpy as np
from pq_interaction import *

K = 1.4399645e6/144/1.15470054      # q^2/(4 pi eps0 L) in eV, q=e/12, L in fm
PART = sys.argv[1] if len(sys.argv) > 1 else "all"
print(f"k = {K:.1f} eV")

if PART in ("pairs", "all"):
    print("\n[1] coefficients: GE(uniform) GE(rhombic min..max over 3x3 apex choices) GM")
    u = up(0, 0); T4 = tetra()[0]
    rot = lambda t, r: np.roll(t, r, axis=0)
    def hinge(th):
        """Triangle sharing edge (0,0)-(1,0) with up(0,0), at interior dihedral th."""
        return np.array([[.5, H*np.cos(th), H*np.sin(th)], [1, 0, 0], [0, 0, 0.]])
    def flip(t, d):                    # facing copy: opposite outward normal
        return (t + [0, 0, d])[[0, 2, 1]]
    octa = hinge(np.arccos(-1/3))
    cases = [("self", u, u), ("edge, coplanar 180", u, hinge(np.pi)), ("edge, 109.47", u, octa),
             ("edge, tetra 70.53", u, hinge(np.arccos(1/3))), ("vertex, coplanar same way up", u, up(1, 0))]
    cases += [(f"face-to-face d={d}L", u, flip(u, d)) for d in (0, .1, .25, .5, 1)]
    for nm, a, b in cases:
        e, m = GE(a, b, 4), GM(a, b, 4)
        R = [GE(rot(a, i), rot(b, j), 3, True) for i in range(3) for j in range(3)]
        print(f"  {nm:30s} {e:8.4f}  {min(R):8.4f}..{max(R):8.4f}  {m:+8.4f}")
    print("  tetra check vs tetra():", GE(T4[0], T4[1], 4), GM(T4[0], T4[1], 4))

    print("\n[2] hinge scan, J/k (opposite charges have -J)")
    for deg in (5, 20, 40, 60, 70.53, 90, 109.47, 140, 180):
        t = hinge(np.radians(deg)); e, m = GE(u, t, 4), GM(u, t, 4)
        print(f"  {deg:7.2f}  b=0 {e:.4f}  b=1 {e-m:.4f}")

    def full(E, M, s, b2):
        """total field energy at fixed flux: self+pair electric + 1/2 Phi L^-1 Phi"""
        s = np.asarray(s, float); el = .5*s@E@s
        if b2 == 0: return el
        phi = np.diag(M)*s
        return el + .5*b2*phi@np.linalg.solve(M, phi)

    print("\n[3] tetryon (n=1 faces): pair energy /k and total field energy /k")
    E, M = matrices(T4)
    for nm, s in (("4-0", [1]*4), ("3-1", [1,1,1,-1]), ("2-2", [1,1,-1,-1])):
        s = np.array(s); o = ~np.eye(4, dtype=bool)
        p = [.5*(np.outer(s, s)*(E-b*M))[o].sum() for b in (0, 1)]
        print(f"  {nm}: pair b0 {p[0]:+.4f} b1 {p[1]:+.4f} | total b0 {full(E,M,s,0):.4f} b1 {full(E,M,s,1):.4f}")

    print("\n[5] fixed-flux exact (many-body) check, planar, per PQ, b2=1")
    for nm, sg in (("same", 1), ("alternating", -1)):
        out = []
        for n in range(1, 8):
            T, s = [], []
            for i in range(n):
                for j in range(n-i):
                    T.append(up(i, j)); s.append(1)
                    if i+j < n-1: T.append(down(i, j)); s.append(sg)
            E, M = matrices(np.array(T)); out.append(full(E, M, s, 1)/n**2)
        print(" ", nm, np.round(out, 4))

    print("\n[6] lowest sign pattern by exhaustive search, planar n<=4, b2=0 and 1")
    for n in (2, 3, 4):
        T, a = [], []
        for i in range(n):
            for j in range(n-i):
                T.append(up(i, j)); a.append(1)
                if i+j < n-1: T.append(down(i, j)); a.append(-1)
        E, M = matrices(np.array(T)); a = np.array(a)
        S = np.array(list(itertools.product([1, -1], repeat=n*n)))
        for b in (0, 1):
            J = E-b*M; J = J-np.diag(np.diag(J)); v = .5*np.einsum('ki,ij,kj->k', S, J, S)
            k = v.argmin(); print(f"  n={n} b2={b}: min {v[k]:.4f} net {abs(S[k].sum())}; alternating {.5*a@J@a:.4f} net {a.sum()}")

    print("\n[7] tetryon with n^2 PQs per fascia, pair energy per PQ /k (uniform)")
    for n in range(1, 6):
        T, U, F = tetra(n); E, M = matrices(T); o = ~np.eye(len(T), dtype=bool); r = []
        for sf in ([1,1,1,1], [1,1,1,-1], [1,1,-1,-1]):
            s = np.array(sf)[F]*U
            r += [.5*(np.outer(s, s)*(E-b*M))[o].sum()/len(T) for b in (0, 1)]
        print(f"  n={n} N={len(T)}:", " ".join(f"{x:+.4f}" for x in r), "(4-0 b0,b1; 3-1; 2-2)")

nmax = 60
ns = [1,2,3,4,5,6,8,10,15,20,25,30,40,50,60]
for rh in [r for r, p in ((False, "uniform"), (True, "rhombic")) if PART in (p, "all")]:
    P = Plane(nmax, rh)
    for nm, su, sd in (("all same sign", 1, 1), ("alternating", 1, -1)):
        print(f"\n[4] planar fascia, {'rhombic' if rh else 'uniform'} E-support, {nm}: pair energy per PQ /k")
        X = {n: P.energy(n, su, sd) for n in range(1, nmax+1)}
        for b2 in (0, 1, 'mag only'):
            f = lambda n: (-X[n][3] if b2 == 'mag only' else X[n][1]-b2*X[n][3])/n**2
            v = np.array([f(n) for n in range(1, nmax+1)])
            d = np.diff(v); mono = 'increasing' if (d > 0).all() else 'decreasing' if (d < 0).all() else f'NON-MONOTONE min n={v.argmin()+1} max n={v.argmax()+1}'
            print(f"  b2={b2}: {mono};", " ".join(f"{n}:{f(n):.3f}" for n in ns))
            if nm == "alternating":
                x = np.arange(12, nmax+1.); A = np.stack([x**0, 1/x, 1/x**2], 1)
                c, *_ = np.linalg.lstsq(A, v[11:], rcond=None)
                print(f"     fit A+B/n+C/n^2: {c.round(4)}  max resid {np.abs(A@c-v[11:]).max():.1e}")
        tot = np.array([(sum(X[n][:2]))*n for n in range(1, nmax+1)])
        print("  fixed-size fascia, total electric energy increasing:", (np.diff(tot) > 0).all())
        small = np.array([(X[n][0]+X[n][1])/n**2 for n in range(1, nmax+1)])
        print("  electric self+pair per PQ: min", small.min().round(4), "at n=", small.argmin()+1)
