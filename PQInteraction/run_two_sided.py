#!/usr/bin/env python3
"""Rerun with charge polarity opposed on opposite faces of each quoin.

  T : one true charge s*q per PQ (sections 1-8)
  D : outer face +s*q, inner face -s*q, a distance t apart (net charge zero); ordinary electrostatics
  V : polarity set by the side it is viewed from: U = s_i s_j eta_ij eta_ji GE, eta = +1 if j is on i's outer side
usage: run_two_sided.py STL_DIR check|particles|levels [STL numbers]
"""
import itertools
import sys
from multiprocessing import Pool
import numpy as np
from pq_interaction import *
from run_assemblies import load, charges, split, K

TIE = 0.02                                   # k; symmetry-equivalent patterns differ by quadrature error
T0 = 0.01                                    # quoin thickness / side in the planck_quoin CAD model


def normal(x):
    n = np.cross(x[1]-x[0], x[2]-x[0]); return n/np.linalg.norm(n)


def shared(x, y): return int((np.linalg.norm(x[:, None]-y[None], axis=2) < .004).sum())


def gd(x, y, t, m=None):
    if m is None:
        d = np.linalg.norm(x.mean(0)-y.mean(0)); m = {0: 2 if d < 2 else 1, 1: 3, 2: 5, 3: 5}[shared(x, y)]
    nx, ny = normal(x)*t, normal(y)*t; r = 0
    for p in rhombus(x):
        P, w = quad(p, m)
        for q in rhombus(y):
            r += w@(mean_potential(q, P)-mean_potential(q, P-nx)-mean_potential(q-ny, P)+mean_potential(q-ny, P-nx))/4
    return r


def eta(x, y):
    d = (y.mean(0)-x.mean(0))@normal(x); return 1 if d > -1e-3 else -1


def cell(a):
    x, y, t = a; d = np.linalg.norm(x.mean(0)-y.mean(0)); m = 3 if d < .05 else 2 if d < 1.3 else 1 if d < 2.5 else 0
    g = GE(x, y, m, True); return g, gd(x, y, t), eta(x, y)*eta(y, x)*g


def mats(T, pool, t=T0):
    N = len(T); I, J = np.tril_indices(N, -1); Z = np.concatenate([T[I], T[J]], 1)
    key = np.round(np.linalg.norm(Z[:, :, None]-Z[:, None], axis=3)[:, *np.triu_indices(6, 1)], 3)
    side = np.array([[round(float((z[3:].mean(0)-z[0])@normal(z[:3])), 3), round(float((z[:3].mean(0)-z[3])@normal(z[3:])), 3)] for z in Z])
    _, f, inv = np.unique(np.concatenate([key, side], 1)+0., axis=0, return_index=True, return_inverse=True)
    R = np.array(pool.map(cell, [(T[I[q]], T[J[q]], t) for q in f], chunksize=4))[inv.ravel()]
    M = np.zeros((3, N, N)); M[:, I, J] = R.T; M[:, J, I] = R.T; return M


en = lambda M, s: .5*np.einsum('i,qij,j->q', s, M, s)


def check(d, pool):
    a, b = load(d, 4)[:2]; c = load(d, 7); print("D kernel, quadrature levels 3..6: self, shared edge, bonded, shared vertex")
    v = next((x, y) for x, y in itertools.combinations(load(d, 11), 2) if shared(x, y) == 1)
    bond = next((x, y) for x, y in itertools.combinations(c, 2) if shared(x, y) == 3)
    for m in (3, 4, 5, 6): print("  ", m, *(f"{gd(x, y, T0, m):+.5f}" for x, y in ((a, a), (a, b), bond, v)))
    print("   ideal capacitor self value 2*4 pi t/(2*A_rh) =", round(8*np.pi*T0/(np.sqrt(3)/4), 4))
    e, p = load(d, 11), load(d, 15); se, sp = charges(11, e)[0][0], charges(15, p)[0][0]
    e = e-e.reshape(-1, 3).mean(0); p = p-p.reshape(-1, 3).mean(0); rng = np.random.default_rng(1)
    U = rng.normal(size=(24, 3)); U /= np.linalg.norm(U, axis=1)[:, None]; U = np.concatenate([U, -U])
    print("electron-proton U*R/(k L), Coulomb value -144; 48 directions in +/- pairs: mean (min..max)")
    for R in (10, 40):
        out = []
        for u in U:
            q = p+R*u; g = np.array([[1/np.linalg.norm(x.mean(0)-y.mean(0)) for y in q] for x in e])
            h = np.array([[eta(x, y)*eta(y, x) for y in q] for x in e]); S = np.outer(se, sp)
            ce = np.array([sum(z.mean(0) for z in rhombus(x))/2 for x in e]); cp = np.array([sum(z.mean(0) for z in rhombus(x))/2 for x in q])
            ne, np_ = np.array([normal(x) for x in e]), np.array([normal(x) for x in q]); pot = lambda A, B: 1/np.linalg.norm(A[:, None]-B[None], axis=2)
            D = pot(ce, cp)-pot(ce-T0*ne, cp)-pot(ce, cp-T0*np_)+pot(ce-T0*ne, cp-T0*np_)
            out.append([(S*pot(ce, cp)).sum()*R, (S*D).sum()*R, (S*h*g).sum()*R])
        out = np.array(out)
        for q, l in enumerate("TDV"): print(f"   R={R}L {l}: {out[:, q].mean():+.4g} ({out[:, q].min():+.4g}..{out[:, q].max():+.4g})")


def particles(d, pool):
    sT = GE(up(0, 0), up(0, 0), 4, True)/2; sD = gd(up(0, 0), up(0, 0), T0, 5)/2
    print(f"self energy per PQ /k: T {sT:.4f}, D {sD:.4f}\npair energy /k: T, D, V | total incl. self in keV: T, D"); G = {}
    for k, nm in ((4, "tetryon 0"), (6, "tetryon -"), (7, "up"), (8, "down"), (11, "electron"), (13, "neutrino"), (15, "proton"), (16, "neutron"), (17, "deuteron")):
        T = load(d, k); s = np.r_[G[15], G[16]] if k == 17 else charges(k, T)[0][0]; G[k] = s; M = mats(T, pool); x = en(M, s); N = len(T)
        print(f"  {nm:10s} [{(s>0).sum()}-{(s<0).sum()}] {x[0]:+8.2f} {x[1]:+8.3f} {x[2]:+8.2f} | {(x[0]+N*sT)*K:8.1f} {(x[1]+N*sD)*K:7.1f}")
        if k in (4, 11):
            y = en(mats(T, pool, .1), s)[1]; z = gd(up(0, 0), up(0, 0), .1, 4)/2; print(f"             D with t = 0.1 L: pair {y:+.2f} k, total {(y+N*z)*K:.1f} keV")
        if N == 12:
            P = np.array(list(itertools.product((1, -1), repeat=12))); sel = P[P.sum(1) == s.sum()]
            print("             rank among same net count:", {l: f"{int((.5*np.einsum('ki,ij,kj->k', sel, M[q], sel) < x[q]-TIE).sum())+1}/{len(sel)}" for q, l in enumerate("TDV") if l != "D"})   # D differences are below TIE
        if k == 17: print("             proton-neutron coupling keV: T, D, V:", *(f"{s[:36]@M[q, :36, 36:]@s[36:]*K:+.2f}" for q in range(3)))


def levels(d, pool, only):
    print("n^2 PQs per fascia, pair energy per PQ /k")
    for k, nm in ((4, "tetryon 0"), (7, "up"), (8, "down"), (11, "electron"), (13, "neutrino")):
        if only and str(k) not in only: continue
        F = load(d, k); s0 = charges(k, F)[0][0]; o = []
        for n in (1, 2, 3, 4):
            Z = [split(t, n) for t in F]; T = np.concatenate([z[0] for z in Z]); s = np.concatenate([q*np.array(z[1]) for q, z in zip(s0, Z)])
            o.append(en(mats(T, pool), s)/len(T))
        for q, l in enumerate("TDV"): print(f"  {nm:10s} {l}", " ".join(f"n={i+1}:{x[q]:+.4f}" for i, x in enumerate(o)), flush=True)


if __name__ == '__main__':
    with Pool(1 if len(sys.argv) > 3 else 4) as p:
        {'check': check, 'particles': particles}.get(sys.argv[2], lambda d, p: levels(d, p, sys.argv[3:]))(sys.argv[1], p)
