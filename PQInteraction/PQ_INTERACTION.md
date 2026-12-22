# The PQ–PQ interaction coefficient and fascia population stability

Framework: Tetryonics (Kelvin C. Abraham); definitions taken from James M. Moore's
notes in this repository. Code: `pq_interaction.py`, `run_populations.py`; output: `results.txt`.

**Status.** This is ordinary classical electromagnetism applied to the PQ geometry the
framework postulates. It tests what follows *if* those postulates hold. It is not evidence for them.

## 1. Result

$$
\boxed{J_{ij}=\frac{q_Q^2}{4\pi L}\left[\frac{G^E_{ij}}{\varepsilon_0}-\mu_0\left(\frac{\Omega_Q}{3L}\right)^2G^M_{ij}\right]},\qquad
U_{ij}=s_is_jJ_{ij},\quad s=\pm1
$$

$$
G^E_{ij}=\frac{1}{A_iA_j}\iint\frac{L}{|\mathbf r-\mathbf r'|}\,dA\,dA',\qquad
G^M_{ij}=\frac{1}{A_iA_j}\iint\frac{L\;\hat{\mathbf t}\cdot\hat{\mathbf t}'}{|\mathbf r-\mathbf r'|}\,dA\,dA'
$$

With $\beta=\Omega_Q/(3Lc)$ this is $J_{ij}=k\,[G^E_{ij}-\beta^2G^M_{ij}]$, where
$k=q_Q^2/(4\pi\varepsilon_0L)=8.66$ keV. The assembly energy is

$$E=\sum_i\left(\epsilon_{PQ}+E^{self}_i\right)+\sum_{i<j}s_is_jJ_{ij}.$$

$G^E,G^M$ are pure numbers fixed by separation and orientation.

## 2. Inputs

| Quantity | Value used | Origin |
|---|---|---|
| $q_Q$ | $1.335\times10^{-20}$ C $=e/12$ | repo value 1.33518e-20. The repo unit "C·s" is read here as C |
| $L$ | $1.1547\times10^{-15}$ m | repo |
| charge sign ↔ circulation sense | locked, about the outward normal | repo ("positive = clockwise") |
| flux held fixed | sets the minus sign on $G^M$ | repo ("ideal quantum inductor") |
| charge spread uniformly on its support | — | **assumed here** |
| current parallel to edges, $v=\Omega_Q/3L$ | — | **assumed here** ($\Omega_Q$ = speed × perimeter) |
| rhombic support = apex + central sub-triangle | — | **assumed here**; the repo does not define it |

Both the whole-triangle and rhombic supports were computed.

**$\Omega_Q$ is a problem.** The repo's $h=m\Omega$ gives $\Omega=9.0\times10^{16}$ m²/s for $m_z$
($\beta\approx9\times10^{22}$), or $9.0\times10^{-3}$ m²/s for $m_n$ ($\beta\approx8.7\times10^3$). Both are
faster than light around a PQ perimeter. The causal limit is $\Omega_Q\le3Lc=1.04\times10^{-6}$ m²/s.
$\beta$ is therefore left free. The population conclusions below hold for every $\beta$.

## 3. Coefficients

| Pair | $G^E$ whole triangle | $G^E$ rhombic (range over apex choices) | $G^M$ |
|---|---|---|---|
| coplanar, shared edge (180°) | 1.874 | 1.263 – 2.452 | −0.094 |
| shared edge, 109.47° | 2.075 | 1.494 – 2.742 | −0.136 |
| shared edge, 70.53° (tetryon) | 2.420 | 1.950 – 3.251 | −0.224 |
| shared vertex, coplanar | 1.056 | 0.820 – 1.445 | −0.013 |
| face-to-face, 0.5 L | 1.614 | 1.647 – 1.763 | −0.071 |
| face-to-face, contact | 4.395 | 4.599 – 6.269 | −1.332 |

1. **Like repels, unlike attracts, in every arrangement tested.** Circulation reinforces the electric
   term rather than opposing it, because sign and circulation are locked.
2. For the whole-triangle support $|G^M|\le G^E$ exactly, so for $\beta\le1$ induction cannot reverse a sign.
3. The rhombic field makes edge coupling depend on which way each apex points, by up to a factor of about 2.
4. **The dihedral angle is not selected.** $J$ rises steadily as the hinge closes, so an unlike pair folds flat
   and a like pair opens to 180°. 70.53° comes from imposed closure, not from an energy minimum.

Tetryon pair energies ($\beta=0$ / $\beta=1$, in $k$): [4-0] +14.52 / +15.87; [3-1] 0 / 0; [2-2] −4.84 / −5.29.
The neutral tetryon is lowest.

## 4. Increasingly populated fasciae ($N=n^2$)

Pair energy per PQ, in $k$, whole-triangle support, $\beta=0$:

| n | 1 | 2 | 3 | 5 | 10 | 25 | 60 |
|---|---|---|---|---|---|---|---|
| all same sign | 0 | 2.20 | 4.39 | 8.79 | 19.8 | 52.7 | 129.6 |
| alternating (net $n$) | 0 | −0.61 | −0.85 | −1.06 | −1.24 | −1.36 | −1.42 |

* Same sign: rises at every step. Smallest population wins.
* Alternating: falls at every step, towards about −1.46. Largest population wins; there is no stopping point.
* This holds for $n=1\ldots60$, for both supports, and for the electric and magnetic parts separately,
  so no value of $\beta$ changes it.
* Folding alternating fasciae into a tetryon does not help ($n\le5$): energy per PQ still falls at every step.
* With $\epsilon_{PQ}=m_nc^2=41.4$ keV $=4.78k$ added, total energy rises with every added PQ, because 4.78 exceeds 1.46.
* The alternating pattern is not itself the lowest. Exhaustive search ($n=2,3,4$) finds lower patterns with smaller net charge.

**No population is selected.**

## 5. Why, and what is missing

*Size.* Every term scales as $1/L$ (at fixed $\beta$), so $E(\lambda L)=E(L)/\lambda$. The total field energy is
positive, so an assembly can always lower it by expanding. $l_q$ has to be imposed; these dynamics do not produce it.

*Population.* For the alternating fascia, per PQ,

$$\frac{E}{N}\approx A+\frac{B}{n}+\frac{C}{n^2},\qquad A=-1.460k,\;B=+2.559k,\;C=-3.92k .$$

$B>0$ is an edge cost: it always favours growth. An interior minimum needs a further term $+Dn$ per PQ,
a cost growing faster than the number of PQs. Then

$$n_*\approx\sqrt{B/D}.$$

**The missing principle must supply $D$ from something not already in $J_{ij}$.** It must carry its own scale.
Candidates: a vacuum (ZPF) pressure, a curvature or closure cost, a fixed uncompensated charge fraction, or
a quantisation rule that forbids other populations outright. The last is a selection rule, not a stability condition.

*Test for any candidate.* The repo's own counts already fix the targets. 22,500 quanta over a baryon's 36 fasciae
is $625=25^2$ per fascia; a lepton's 12 over 12 is $1$. The principle must give $n_*=25$ for one topology and
$n_*=1$ for the other, **with no fitted constant**. For $n_*=25$, $D\approx0.0036k\approx31$ eV. That number is
reverse-engineered from 25, so it is a target and not a prediction.

*A trap.* A uniform excess charge fraction $f$ gives $D=2.197f^2k$, hence $n_*\approx1/f$. Setting $f=1/n$ (net charge $n$
among $n^2$ PQs) then appears to "predict" 25, but it returns roughly whatever $n$ was put in, and that charge is already counted in $B$.

## 6. Checks and limits

* Kernels agree with independent Monte Carlo integration (4 million samples) within about 1.6 standard errors.
* $n^2$ same-sign PQs must equal one large triangle ($E\propto n^3$): satisfied to 1 part in $10^4$.
* The magnetic tail matches the dipole–dipole law.
* Solving the full mutual-inductance problem at fixed flux ($n\le7$, $\beta=1$) leaves both trends unchanged.
* Not covered: quantum effects, radiation, non-uniform charge, partly filled shells, tetryons beyond $n=5$, and
  $n>60$ (extrapolated by the fit).
