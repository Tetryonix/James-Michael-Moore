#!/usr/bin/env python3
"""J_ij on the CAD assemblies (Quoin Maxwell-EE Suite v15 STLs).

usage: run_assemblies.py STL_DIR [particles | levels [STL numbers]]
Facet encoding (checked against the CAD preview): vertex 0 = E apex, vertices 1, 2 = base corners,
counter-clockwise from outside. Charges are not in the STLs: VIS lists those read off the preview;
the rest follow from the tetryon make-up of each quark, opposite charge on bonded faces, and the lepton and
baryon plates.
"""
import glob
import itertools
import os
import re
import sys
from multiprocessing import Pool
import numpy as np
from pq_interaction import *
from run_dipole import GN, rot

SIDE = 11.5470054; G_EQ = 0.4694; K = 8.660
VIS = {4: '0+ 1+', 5: '0+ 1+', 6: '0- 1-', 7: '0+ 1+ 7+ 11+', 8: '5+ 7- 9+', 9: '5- 7- 9-', 10: '5+ 7- 11-',
       11: '1- 6- 7- 9- 11-', 12: '1+ 6+ 7+ 9+ 11+', 13: '1- 6+ 7+ 9- 11+', 14: '1+ 6- 7- 9+ 11-',
       15: '6+ 7+ 8+ 15- 17+ 25+ 29+ 34+ 35+', 16: '3- 6- 7- 9+ 17+ 26- 34- 35-'}
QUARK = {'u': (2, 4), 'd': (0, 2), 'U': (2, 0), 'D': (4, 2)}        # positives in (centre, each outer) tetryon


def load(d, k):
    p = [f for f in glob.glob(os.path.join(d, '*.stl')) if re.search(rf'(^|-){k:02d}_', os.path.basename(f))]
    v = re.findall(r'vertex\s+(\S+)\s+(\S+)\s+(\S+)', open(p[0]).read())
    return np.array(v, float).reshape(-1, 3, 3)/SIDE


def bonds(T):
    c = T.mean(1); return [(i, j) for i in range(len(T)) for j in range(i) if np.linalg.norm(c[i]-c[j]) < .005]


def charges(k, T):
    """All sign patterns consistent with make-up, bonds and preview."""
    N = len(T); B = bonds(T); vis = {int(x[:-1]): (1 if x[-1] == '+' else -1) for x in VIS.get(k, '').split()}
    kinds = {4: [2], 5: [4], 6: [0], 11: [0]*3, 12: [4]*3, 13: [2]*3, 14: [2]*3}.get(k)
    if kinds is None:
        kinds = []
        for q, name in enumerate({7: 'u', 8: 'd', 9: 'U', 10: 'D', 15: 'udu', 16: 'dud'}[k]):
            deg = [sum(1 for i, j in B if {i//4, j//4} & {t} and i//12 == j//12 == q) for t in range(3*q, 3*q+3)]
            kinds += [QUARK[name][0] if x == 2 else QUARK[name][1] for x in deg]
    opts = [[p for p in itertools.product((1, -1), repeat=4) if p.count(1) == m and
             all(vis.get(4*t+a, s) == s for a, s in enumerate(p))] for t, m in enumerate(kinds)]
    sols = [()]
    for t, o in enumerate(opts):
        sols = [s+p for s in sols for p in o if all((s+p)[i] == -(s+p)[j] for i, j in B if i//4 == t)]
    sols = np.array(sols)
    if k in (13, 14):                     # lepton plates: the six faces meeting at the shared edge are alike
        V, c = np.unique(np.round(T.reshape(-1, 3), 3)+0., axis=0, return_counts=True); hub = V[c == c.max()]
        inner = np.array([sum(np.abs(t-h).max(1).min() < .01 for h in hub) == 2 for t in T])
        sols = np.array([x for x in sols if (x[inner] == (-1 if k == 13 else 1)).all()])
    if k in (15, 16):                     # baryon plates: 6-fan + 5-fan of free faces around the common vertex
        V, c = np.unique(np.round(T.reshape(-1, 3), 3)+0., axis=0, return_counts=True); hub = V[c.argmax()]
        free = [i for i in range(N) if i not in {x for b in B for x in b} and np.abs(T[i]-hub).max(1).min() < .01]
        assert len(free) == 11
        sols = np.array([x for x in sols if (x[free] > 0).sum() == {15: 10, 16: 7}[k]])
    assert len(sols) == 1, (k, len(sols))
    return sols, B


def cell(a):
    x, y = a; d = np.linalg.norm(x.mean(0)-y.mean(0)); m = 3 if d < .05 else 2 if d < 1.3 else 1 if d < 2.5 else 0
    return GE(x, y, m, True), GM(x, y, m), GN(x, y, m)


def mats(T, pool):
    N = len(T); ij = [(i, j) for i in range(N) for j in range(i)]
    I, J = np.array(ij).T; Z = np.concatenate([T[I], T[J]], 1)      # six labelled vertices per pair
    key = np.round(np.linalg.norm(Z[:, :, None]-Z[:, None], axis=3)[:, *np.triu_indices(6, 1)], 3)
    _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)   # congruent pairs once
    M = np.zeros((3, N, N)); R = np.array(pool.map(cell, [(T[I[f]], T[J[f]]) for f in first], chunksize=20))[inv.ravel()]
    for (i, j), r in zip(ij, R): M[:, i, j] = M[:, j, i] = r
    return M


W = {'electric': (1, 0, 0), 'b=1': (1, -1, 0), 'b=1,g=eq': (1, -1, G_EQ), 'b=1,g=1': (1, -1, 1)}
en = lambda M, s: .5*np.einsum('i,qij,j->q', s, M, s)


def particles(d, pool):
    names = dict(zip(range(4, 19), ("tetryon 0", "tetryon +", "tetryon -", "up", "down", "anti-up", "anti-down", "electron", "positron",
                 "neutrino", "anti-neutrino", "proton", "neutron", "deuteron", "deuterium")))
    print("pair energy /k; [n] = number of charge patterns consistent with preview; range over them where n>1")
    print(f"{'':14s}{'E':>9s}{'circ GM':>9s}{'dipole GN':>10s} |", " ".join(f"{w:>18s}" for w in W)); S = {}
    for k in range(4, 19):
        T = load(d, k)
        if k < 17: s, B = charges(k, T)
        else:
            sg = []
            for a, src in ((0, None), (36, None)):       # congruence match of labelled facets to proton / neutron
                D = lambda X: np.linalg.norm(X.reshape(-1, 3)[:, None]-X.reshape(-1, 3)[None], axis=2)
                for q in (15, 16):
                    if np.abs(D(T[a:a+36])-D(load(d, q))).max() < 2e-3: sg.append((q, S[q])); break
                else: raise SystemExit(f"{k}: block {a} matches neither nucleon")
            if k == 18: print("   blocks:", [names[q] for q, _ in sg])
            s = np.array([np.r_[x, y, -np.ones(12, int)][:len(T)] for x in sg[0][1] for y in sg[1][1]]); order = [q for q, _ in sg]
        S[k] = s; M = mats(T, pool); X = np.array([en(M, x) for x in s]); n = (s > 0).sum(1)
        rng = lambda v: f"{v.min():+.2f}" if np.ptp(v) < .005 else f"{v.min():+.1f}..{v.max():+.1f}"
        print(f"{names[k]:14s}{rng(X[:,0]):>9s}{rng(X[:,1]):>9s}{rng(X[:,2]):>10s} |", " ".join(f"{rng(X@np.array(w)):>18s}" for w in W.values()),
              f" [{len(s)}] +{set(n.tolist())} of {len(T)}")
        if len(T) == 12:                             # exhaustive test of the assigned pattern
            P = np.array(list(itertools.product((1, -1), repeat=12))); net = P.sum(1)
            for lab, w in W.items():
                J = np.tensordot(w, M, 1); v = .5*np.einsum('ki,ij,kj->k', P, J, P); mine = .5*s[0]@J@s[0]; sel = net == s[0].sum()
                print(f"      {lab:9s} rank among same net charge {int((v[sel] < mine-.02).sum())+1}/{sel.sum()}, lowest {v[sel].min():+.2f}; among all 4096: {int((v < mine-.02).sum())+1}, lowest {v.min():+.2f}")
        if k in (11, 15):
            tot = X[:, 0]+len(T)*GE(T[0], T[0], 4, True)/2
            print(f"      total electrostatic energy incl. self: {rng(tot)} k = {rng(tot*K)} keV")
        if k == 17:
            c = np.array([[x[:36]@M[q, :36, 36:]@x[36:] for q in range(3)] for x in s]); OM = (0.0012/(3*1.15470054e-15*299792458))**2
            print(f"      beta^2 for Omega=0.0012 read as speed x perimeter: {OM:.4g}; circulation P-N energy {rng(-c[:,1]*OM*K/1e6)} GeV; tetryon 0 {-0.4486*OM*K/1e6:+.2f} GeV")
            c = np.array([[x[:36]@M[q, :36, 36:]@x[36:] for q in range(3)] for x in s])
            print("   proton-neutron coupling /k: E, GM, GN:", [rng(c[:, q]) for q in range(3)], " keV:", {l: rng(c@np.array(w)*K) for l, w in W.items()})


def split(t, n):
    """n^2 PQs filling a facet, apex direction kept; returns triangles and +1/-1 for up/down."""
    a, b, c = t; e1, e2 = (b-a)/n, (c-a)/n; g = lambda i, j: (a+i*e1+j*e2)*n; T, U = [], []
    for i in range(n):
        for j in range(n-i):
            T.append([g(i, j), g(i+1, j), g(i, j+1)]); U.append(1)
            if i+j < n-1: T.append([g(i+1, j+1), g(i, j+1), g(i+1, j)]); U.append(-1)
    return np.array(T), U


def levels(d, pool, only=()):
    print("\nn^2 PQs per fascia at fixed PQ size, alternating, facet charge = net n: pair energy per PQ /k")
    for k, nm in ((4, "tetryon 0"), (7, "up"), (8, "down"), (11, "electron"), (13, "neutrino")):
        if only and str(k) not in only: continue
        T0 = load(d, k); s0 = charges(k, T0)[0][0]; out = []
        for n in range(1, 7 if k == 4 else 5):
            Z = [split(t, n) for t in T0]; T = np.concatenate([z[0] for z in Z]); s = np.concatenate([q*np.array(z[1]) for q, z in zip(s0, Z)])
            out.append(en(mats(T, pool), s)/len(T))
        for lab, w in list(W.items())+[('circ only', (0, -1, 0))]: print(f"  {nm:10s}{lab:10s}", " ".join(f"n={i+1}:{x@np.array(w):+.3f}" for i, x in enumerate(out)))


if __name__ == '__main__':
    part = sys.argv[2] if len(sys.argv) > 2 else 'all'
    with Pool(1 if part == 'levels' else 4) as p:
        if part in ('particles', 'all'): particles(sys.argv[1], p)
        if part in ('levels', 'all'): levels(sys.argv[1], p, sys.argv[3:])
