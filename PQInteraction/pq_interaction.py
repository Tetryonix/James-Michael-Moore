#!/usr/bin/env python3
"""PQ-PQ interaction coefficients and fascia population energies.

Units: length L = PQ side, energy k = q^2/(4 pi eps0 L), q = e/12, beta = v/c.

  U_ij = s_i s_j k [ GE_ij - beta^2 GM_ij ]
  GE   = << L/|r-r'| >>              over the two charge supports
  GM   = << (t.t') L/|r-r'| >>       over the two circulation sheets

t is the unit circulation direction (parallel to the nearest edge,
right-handed about the outward normal for s=+1).
-GM is the mechanical (fixed-flux, first-order) sign of the inductive energy.
"""
import numpy as np
from scipy.signal import fftconvolve

H = np.sqrt(3) / 2
_a, _b = 0.059715871789770, 0.470142064105115
_c, _d = 0.797426985353087, 0.101286507323456
_BARY = np.array([[1/3]*3, [_a,_b,_b],[_b,_a,_b],[_b,_b,_a],
                  [_c,_d,_d],[_d,_c,_d],[_d,_d,_c]])
_W = np.array([.225] + [0.132394152788506]*3 + [0.125939180544827]*3)


def subdivide(tris, m):
    for _ in range(m):
        a, b, c = tris[:, 0], tris[:, 1], tris[:, 2]
        ab, bc, ca = (a+b)/2, (b+c)/2, (c+a)/2
        tris = np.concatenate([np.stack(t, 1) for t in
                               ((a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca))])
    return tris


def quad(tri, m):
    """Points and weights (sum 1) for the mean over a triangle."""
    T = subdivide(np.asarray(tri, float)[None], m)
    return np.einsum('qv,tvx->tqx', _BARY, T).reshape(-1, 3), np.tile(_W, len(T))/len(T)


def mean_potential(tri, P):
    """Exact mean of 1/|P-r'| over a flat triangle (Wilton et al. 1984)."""
    tri = np.asarray(tri, float)
    n = np.cross(tri[1]-tri[0], tri[2]-tri[0]); A2 = np.linalg.norm(n); n = n/A2
    d = np.abs((P - tri[0]) @ n)
    out = np.zeros(len(P))
    for i in range(3):
        a, b = tri[i], tri[(i+1) % 3]
        l = (b-a)/np.linalg.norm(b-a); u = np.cross(l, n)
        lp, lm, p0 = (b-P)@l, (a-P)@l, (a-P)@u
        R0sq = p0**2 + d**2
        Rp, Rm = np.sqrt(lp**2+R0sq), np.sqrt(lm**2+R0sq)
        flip = lm + lp < 0                      # avoid cancellation
        lo, hi = np.where(flip, -lp, lm), np.where(flip, -lm, lp)
        Ro, Rh = np.where(flip, Rp, Rm), np.where(flip, Rm, Rp)
        with np.errstate(divide='ignore', invalid='ignore'):
            lg = np.log((Rh+hi)/(Ro+lo))
        lg = np.where(np.abs(p0) < 1e-13, 0, lg)
        out += p0*lg - d*(np.arctan2(p0*lp, R0sq+d*Rp) - np.arctan2(p0*lm, R0sq+d*Rm))
    return out/(A2/2)


def coulomb(t1, t2, m=2):
    P, w = quad(t1, m)
    return w @ mean_potential(t2, P)


def sheets(tri):
    c = np.mean(tri, 0)
    return [(np.array([tri[i], tri[(i+1)%3], c]),
             (tri[(i+1)%3]-tri[i])/np.linalg.norm(tri[(i+1)%3]-tri[i])) for i in range(3)]


def rhombus(tri):
    """Rhombic E-support: apex sub-triangle + central sub-triangle (apex = tri[0])."""
    a, b, c = tri; ab, bc, ca = (a+b)/2, (b+c)/2, (c+a)/2
    return [np.array([a, ab, ca]), np.array([ab, bc, ca])]


def GE(t1, t2, m=2, rhombic=False):
    if not rhombic: return coulomb(t1, t2, m)
    return np.mean([coulomb(x, y, m) for x in rhombus(t1) for y in rhombus(t2)])


def GM(t1, t2, m=2):
    return sum((u@v)*coulomb(x, y, m) for x, u in sheets(t1) for y, v in sheets(t2))/9


def up(i, j):
    f = lambda i, j: np.array([i+j/2, j*H, 0.])
    return np.array([f(i, j+1), f(i, j), f(i+1, j)])     # apex first, ccw


def down(i, j):
    f = lambda i, j: np.array([i+j/2, j*H, 0.])
    return np.array([f(i+1, j), f(i+1, j+1), f(i, j+1)])


def tetra(n=1):
    """n^2 PQs per face, vertices ccw seen from outside. Returns tris, up-flag, face."""
    V = n*np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(8)
    T, U, F = [], [], []
    for f, idx in enumerate([(1,2,3),(0,3,2),(0,1,3),(0,2,1)]):
        A, B, C = V[list(idx)]
        if np.dot(np.cross(B-A, C-A), A+B+C) < 0: B, C = C, B
        e1, e2 = (B-A)/n, (C-A)/n; g = lambda i, j: A+i*e1+j*e2
        for i in range(n):
            for j in range(n-i):
                T.append([g(i,j+1), g(i,j), g(i+1,j)]); U.append(1); F.append(f)
                if i+j < n-1:
                    T.append([g(i+1,j), g(i+1,j+1), g(i,j+1)]); U.append(-1); F.append(f)
    return np.array(T), np.array(U), np.array(F)


def level(d): return 3 if d < 1.3 else (1 if d < 4 else 0)


def matrices(T, rhombic=False):
    N = len(T); c = T.mean(1); E = np.zeros((N, N)); M = np.zeros((N, N))
    for i in range(N):
        for j in range(i, N):
            m = level(np.linalg.norm(c[i]-c[j]))
            E[i,j] = E[j,i] = GE(T[i], T[j], m, rhombic); M[i,j] = M[j,i] = GM(T[i], T[j], m)
    return E, M


class Plane:
    """Planar fascia of n^2 PQs, exact pair kernels to `near`, multipole tail beyond."""
    def __init__(self, nmax, rhombic=False, near=6):
        S = 2*nmax+1; self.o = nmax; self.K = {}
        mk = {'u': up, 'd': down}
        for a, b in ('uu', 'ud', 'dd'):
            E = np.zeros((S, S)); M = np.zeros((S, S)); s = mk[a](0, 0)
            P1 = quad(s, 1)[0]
            for di in range(-nmax, nmax+1):
                for dj in range(-nmax, nmax+1):
                    t = mk[b](di, dj); r = t.mean(0)-s.mean(0); d = np.linalg.norm(r)
                    if d < near:
                        E[di+nmax,dj+nmax] = GE(s, t, level(d), rhombic)
                        M[di+nmax,dj+nmax] = GM(s, t, level(d))
                    else:
                        if rhombic:
                            E[di+nmax,dj+nmax] = GE(s, t, 0, True)
                        else:
                            E[di+nmax,dj+nmax] = 1/d + 1/(24*d**3)   # quadrupole
                        M[di+nmax,dj+nmax] = -(H/9)**2/d**3          # dipole
            self.K[a+b] = (E, M)

    def energy(self, n, su, sd):
        """(electric self, electric pair, magnetic self, magnetic pair) sums."""
        o = self.o
        U = np.array([[float(i+j <= n-1) for j in range(n)] for i in range(n)])*su
        D = np.array([[float(i+j <= n-2) for j in range(n)] for i in range(n)])*sd
        cor = lambda A, B: fftconvolve(B, A[::-1, ::-1])
        sl = slice(o-n+1, o+n)
        tot = [0, 0]
        for key, A, B, w in (('uu',U,U,.5),('dd',D,D,.5),('ud',U,D,1.)):
            C = cor(A, B)
            for q in (0, 1): tot[q] += w*np.sum(C*self.K[key][q][sl, sl])
        N = n*n; e0, m0 = self.K['uu'][0][o,o]/2*N, self.K['uu'][1][o,o]/2*N
        return e0, tot[0]-e0, m0, tot[1]-m0
