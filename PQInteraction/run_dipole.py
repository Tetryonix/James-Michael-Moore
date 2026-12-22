#!/usr/bin/env python3
"""Adds the in-plane N-S corner dipole of the ZPF diagrams to J_ij.

  J/k = GE(rhombic) - beta^2 GM + gamma^2 GN,   gamma = g/(q c), g = pole strength
Positive PQ seen from outside, apex up: N in left corner, S in right; negative: swapped.
The swap means GN also carries the factor s_i s_j.

usage: run_dipole.py [pairs|fascia|angles]
"""
import itertools
import sys
from multiprocessing import Pool
import numpy as np
from scipy.signal import fftconvolve
from pq_interaction import *


def corners(t):
    a, b, c = t; ab, bc, ca = (a+b)/2, (b+c)/2, (c+a)/2
    return ((np.array([ab, b, bc]), 1), (np.array([ca, bc, c]), -1))   # N, S


def GN(t1, t2, m=2):
    return sum(p*q*coulomb(x, y, m) for x, p in corners(t1) for y, q in corners(t2))


rot = lambda t, r: np.roll(t, r, axis=0)
hinge = lambda th: np.array([[.5, H*np.cos(th), H*np.sin(th)], [1, 0, 0], [0, 0, 0.]])
NMAX, NEAR = 60, 6


def row(a):
    kind, di = a; s = up(0, 0); out = []
    for dj in range(-NMAX, NMAX+1):
        t = (up if kind == 'uu' else down)(di, dj)
        d = np.linalg.norm(t.mean(0)-s.mean(0)); m = level(d)
        out.append((GE(s, t, m, True), GM(s, t, m) if d < NEAR else -(H/9)**2/d**3, GN(s, t, m)))
    return out


def pairs():
    u = up(0, 0)
    e0, m0, n0 = GE(u, u, 4, True), GM(u, u, 4), GN(u, u, 4)
    print(f"self: GE {e0:.4f} GM {m0:.4f} GN {n0:.4f}; gamma^2 for equal E and M(dipole) self energy = {e0/n0:.4f}")
    print("edge pairs, 9 apex choices: GN range, and like-charge J at beta=0 for gamma^2=1")
    for nm, th in (("180", np.pi), ("109.47", np.arccos(-1/3)), ("70.53", np.arccos(1/3))):
        R = [(GN(rot(u, i), rot(hinge(th), j), 3), GE(rot(u, i), rot(hinge(th), j), 3, True)) for i in range(3) for j in range(3)]
        print(f"  {nm:7s} GN {min(r[0] for r in R):+.4f}..{max(r[0] for r in R):+.4f}   J {min(r[0]+r[1] for r in R):+.4f}..{max(r[0]+r[1] for r in R):+.4f}")
    print("fascia neighbours: up/down GN by shared edge:", [round(float(GN(u, t, 4)), 4) for t in (down(0, 0), down(-1, 0), down(0, -1))])
    degs = np.array([2, 5, 10, 20, 30, 45, 60, 70.53, 80, 90, 109.47, 125, 140, 160, 180])
    print("hinge scan: interior energy minima (deg) over 9 apex choices, unlike (-J) / like (+J)")
    A = np.array([[[f(rot(u, i), rot(hinge(np.radians(d)), j)) for f in
          (lambda a, b: GE(a, b, 3, True), lambda a, b: GM(a, b, 3), lambda a, b: GN(a, b, 3))]
          for d in degs] for i in range(3) for j in range(3)])
    for b2 in (0, 1):
        for g2 in (0, 1, e0/n0, 4):
            J = A[:, :, 0]-b2*A[:, :, 1]+g2*A[:, :, 2]; txt = []
            for sg in (-1, 1):
                mn = [degs[k] for c in sg*J for k in range(1, len(degs)-1) if c[k] < c[k-1] and c[k] < c[k+1]]
                txt.append(f"{[float(x) for x in mn]}")
            print(f"  b2={b2} g2={g2:.2f}: unlike {txt[0]}  like {txt[1]}")
    print("tetryon: lowest pair energy/k over 81 apex choices")
    T = tetra()[0]; P = {}
    for i, j in itertools.combinations(range(4), 2):
        for a, b in itertools.product(range(3), repeat=2):
            x, y = rot(T[i], a), rot(T[j], b)
            P[i, j, a, b] = np.array([GE(x, y, 2, True), GM(x, y, 2), GN(x, y, 2)])
    for nm, s in (("4-0", (1,1,1,1)), ("3-1", (1,1,1,-1)), ("2-2", (1,1,-1,-1))):
        V = np.array([sum(s[i]*s[j]*P[i, j, r[i], r[j]] for i, j in itertools.combinations(range(4), 2))
                      for r in itertools.product(range(3), repeat=4)])
        print(" ", nm, "  ".join(f"g2={g2:.2f}: b0 {(V@[1,0,g2]).min():+.3f} b1 {(V@[1,-1,g2]).min():+.3f}" for g2 in (0, 1, e0/n0)))


def angles():
    """Preferred hinge angle against gamma^2, per apex choice (4-fold finer quadrature)."""
    u = up(0, 0); degs = np.r_[np.arange(4, 180, 4.), 180]
    e0, n0 = GE(u, u, 4, True), GN(u, u, 4); print(f"equal-self-energy gamma^2 = {e0/n0:.3f}")
    for i, j in itertools.product(range(3), repeat=2):
        A = np.array([[f(rot(u, i), rot(hinge(np.radians(d)), j)) for f in
             (lambda a, b: GE(a, b, 4, True), lambda a, b: GM(a, b, 4), lambda a, b: GN(a, b, 4))] for d in degs])
        for b2, (sg, nm) in itertools.product((0, 1), ((-1, 'unlike'), (1, 'like'))):
            out = []
            for g2 in np.r_[np.arange(.05, 3, .05), e0/n0]:
                v = sg*(A@np.array([1, -b2, g2]))
                for k in range(1, len(degs)-1):
                    if v[k] < v[k-1] and v[k] <= v[k+1]:
                        x = degs[k-1:k+2]; p = np.polyfit(x, v[k-1:k+2], 2); out.append((round(float(g2), 2), round(float(-p[1]/2/p[0]))))
            if out: print(f"  apex {i}{j} b2={b2} {nm}: (gamma^2, angle)", sorted(out))


def fascia():
    jobs = [(k, d) for k in ('uu', 'ud') for d in range(-NMAX, NMAX+1)]
    with Pool(4) as p: R = np.array(p.map(row, jobs, chunksize=4))
    K = {'uu': R[:2*NMAX+1], 'ud': R[2*NMAX+1:]}
    self_ = K['uu'][NMAX, NMAX]; g_eq = self_[0]/self_[2]
    for nm, sd in (("same sign", 1), ("alternating", -1)):
        X = []
        for n in range(1, NMAX+1):
            i, j = np.indices((n, n)); U = (i+j <= n-1)*1.; D = (i+j <= n-2)*float(sd)
            c = lambda A, B: fftconvolve(B, A[::-1, ::-1]); sl = slice(NMAX-n+1, NMAX+n)
            Cuu, Cud = c(U, U)+c(D, D), c(U, D)
            X.append([(.5*(Cuu*K['uu'][sl, sl, q]).sum()+(Cud*K['ud'][sl, sl, q]).sum())/n**2-self_[q]/2 for q in range(3)])
        X = np.array(X); print(f"\n{nm}: pair energy per PQ /k")
        show = [1, 2, 3, 5, 10, 25, 60]
        for lab, w in [("N-S dipole part alone", (0,0,1))]+[(f"b2={b} g2={g:.2f}", (1,-b,g)) for b in (0,1) for g in (1, g_eq, 4, 20)]:
            v = X@np.array(w, float); d = np.diff(v)
            st = 'rising' if (d > 0).all() else 'falling' if (d < 0).all() else f'TURNS min n={v.argmin()+1} max n={v.argmax()+1}'
            print(f"  {lab:24s} {st:8s}", " ".join(f"{n}:{v[n-1]:+.3f}" for n in show))
        # smallest gamma^2 at which the monotone trend breaks
        for b in (0, 1):
            base = np.diff(X@np.array([1, -b, 0.])); dn = np.diff(X[:, 2]); sg = np.sign(base[-1])
            bad = [(-base[k]/dn[k], k+1) for k in range(len(dn)) if dn[k]*sg < 0]
            G = np.geomspace(.01, 1e4, 4000); loc = {}
            for g in G:
                v = X@np.array([1, -b, g])
                for k in range(1, NMAX-1):
                    if v[k] < v[k-1] and v[k] < v[k+1]: loc.setdefault(k+1, []).append(g)
            print(f"  b2={b}: interior minimum n*: gamma^2 range:", {n: (round(float(min(g)), 2), round(float(max(g)), 2)) for n, g in sorted(loc.items()) if n in (2, 3, 4, 5, 10, 24, 25, 26, 40)} or "none for gamma^2 in 0.01..10000")
            print(f"  b2={b}: trend first breaks at", tuple(map(float, min(bad))) if bad else "never (dipole part has same trend)")


if __name__ == "__main__":
    part = sys.argv[1] if len(sys.argv) > 1 else "all"
    if part in ("pairs", "all"): pairs()
    if part in ("fascia", "all"): fascia()
    if part in ("angles", "all"): angles()
