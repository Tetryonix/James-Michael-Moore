# The PQ–PQ interaction coefficient and fascia population stability

Framework: Tetryonics (Kelvin C. Abraham); definitions taken from James M. Moore's
notes in this repository. Code: `pq_interaction.py`, `run_populations.py`; output: `results.txt`.

**Status.** This is ordinary classical electromagnetism applied to the PQ geometry the
framework postulates. It tests what follows *if* those postulates hold. It is not evidence for them.

> **Revised.** Sections 1–6 contain the electric and circulation terms only. The ZPF diagrams also show an
> in-plane N–S dipole, added in **section 7**. It changes two statements below: the hinge angle (3.4) and the
> same-sign fascia (4). **Section 8** uses the real CAD assemblies and $\Omega_Q=0.0012$. It finds one real selection
> (the neutral tetryon prefers $n=1$), which overturns the folding bullet in section 4.
> **Section 9** reruns everything with polarity opposed on opposite faces, and fixes the last ambiguous charges from the particle plates.

> **Section 10** corrects the energy accounting: in the framework, rest energy is the PQ count alone, so the Coulomb energies here must not be
> added to it or compared with it as mass.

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

(This sum treats charge as a substance storing energy of its own. That is an assumption of this note, not of the framework; see section 10.)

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
| rhombic support = apex + central sub-triangle | — | confirmed by the ZPF and Permittivity diagrams |
| alternating fascia: + apex-up, − apex-down | — | confirmed by the Permittivity diagram |

Both the whole-triangle and rhombic supports were computed.

**$\Omega_Q$ is a problem.** The repo's $h=m\Omega$ gives $\Omega=9.0\times10^{16}$ m²/s for $m_z$
($\beta\approx9\times10^{22}$), or $9.0\times10^{-3}$ m²/s for $m_n$ ($\beta\approx8.7\times10^3$). Both are
faster than light around a PQ perimeter. The causal limit is $\Omega_Q\le3Lc=1.04\times10^{-6}$ m²/s.
$\beta$ is therefore left free. (Section 8 covers the later value $\Omega_Q=0.0012$.) The population conclusions below hold for every $\beta$.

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
4. **The dihedral angle is not selected by these two terms** (but see section 7). $J$ rises steadily as the hinge closes, so an unlike pair folds flat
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
* Folding alternating fasciae into a tetryon ($n\le5$, whole-triangle support): energy per PQ still falls at every step.
  **With the rhombic field and the real apex orientations this reverses for the neutral tetryon; see section 8.**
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
* $G^N$ matches the dipole–dipole law at long range and Monte Carlo at contact (within 0.9 standard errors).
* Not covered: quantum effects, radiation, non-uniform charge, partly filled shells, tetryons beyond $n=5$, and
  $n>60$ (extrapolated by the fit).

## 7. Adding the in-plane N–S dipole (from the ZPF diagrams)

Each PQ carries N in one base corner sub-triangle and S in the other, swapped between + and −. With pole strength $g$
and $\gamma=g/(q_Qc)$:

$$\boxed{J_{ij}=k\left[G^E_{ij}-\beta^2G^M_{ij}+\gamma^2G^N_{ij}\right]}$$

$G^N$ is the pole–pole average over the corner sub-triangles. Because the poles swap with charge, $U_{ij}=s_is_jJ_{ij}$
still holds. $G^E$ is now the rhombic one throughout. Code: `run_dipole.py`; output: `results_dipole.txt`.

**Coefficients.** For edge-sharing PQs $G^N$ runs from −3.82 to +1.91 (coplanar) and −5.69 to +2.85 (70.53°), depending on
apex orientation. At $\gamma\approx1$ it is as large as the electric term and can reverse the sign of $J$: like charges can attract.

**Fascia populations** ($n\le60$, $\beta=0$ and $1$):

| Fascia | Result |
|---|---|
| same sign, $\gamma^2\lesssim1.9$ | rises; smallest wins |
| same sign, $\gamma^2\gtrsim1.9$ | **finite preferred population**, $n_*$ growing roughly as $\gamma$ (table below) |
| alternating (the diagrammed fascia) | **no interior minimum for any $\gamma^2$ from 0.01 to 10⁴**. Above $\gamma^2\approx0.7$ a barrier appears at $n=2$–$3$, after which energy per PQ falls at every step up to $n=60$ |

| $n_*$ (same sign, $\beta=0$) | 2 | 3 | 4 | 5 | 10 | 25 |
|---|---|---|---|---|---|---|
| $\gamma^2$ | 1.9–6.8 | 6.8–14 | 15–25 | 25–38 | 121–148 | 840–906 |

So this is a genuine stability mechanism, but in the wrong fascia: it acts on same-sign PQs, while the framework's fascia
alternates. It also hands the choice to $\gamma$: reaching 25 needs $g\approx29$–$30\,q_Qc$.

**Hinge angle.** For some apex orientations an unlike pair now has a preferred angle, which moves with $\gamma^2$. It equals 70.53° only near
$\gamma^2\approx0.64$ ($\beta=0$) or $0.76$ ($\beta=1$). Other orientations still fold shut or open flat.

**What $\gamma$ should be.** The diagrams say electric energy is "directly proportional" to magnetic dipole energy but give no constant. If the
two self-energies are equal, $\gamma^2=0.469$: the alternating fascia then falls at every step, same-sign rises at every step, and the
preferred hinge angle is about 43° ($\beta=0$) or 27° ($\beta=1$), not 70.53°. No population is selected.

**Unresolved.** "Charge polarity is opposed on opposite faces of the same quoin" is natural for circulation, but for $q_Q$ it would make a PQ's
net charge zero by Gauss's law, turning the Coulomb term into a short-range one. Here $q_Q$ is a true charge.

## 8. Real assemblies (CAD suite v15) and $\Omega_Q=0.0012$

Code: `run_assemblies.py STL_DIR`; output: `results_assemblies.txt`. The STL files are not copied into this repository.

### 8.1 $\Omega_Q$

$\Omega_Q/c^2=e/12$ holds numerically: $(e/12)c^2=1.19997\times10^{-3}$, against 0.0012 (0.002%). So $\Omega_Q$ and $q_Q$ are one input, not two:

$$q_Q=\kappa\,\frac{\Omega_Q}{c^2}=\kappa\,\varepsilon_0\mu_0\Omega_Q,\qquad \kappa=1\ \text{ampere}$$

* $\kappa$ is needed because (m²/s)/(m²/s²) is seconds, not coulombs. The match depends on the size of the ampere, so
  this *defines* $\Omega_Q$ from $e$. It does not derive $e$.
* It is not the $\Omega$ of $h=m\Omega$ for one quantum: $h/0.0012=5.52\times10^{-31}$ kg $=7.49\,m_n$.
* It cannot also be speed × perimeter of a PQ. That gives $\beta=1155$ ($\beta^2=1.33\times10^6$), and circulation energies of about
  −5.2 GeV for a neutral tetryon whose rest energy in this framework is 0.17 MeV. At $v\le c$ a loop with this $\Omega$ needs a
  perimeter of at least 4.0 pm, over 1000 times the PQ's.

So $\Omega_Q$ fixes $q_Q$, and $\beta$ remains undetermined. Results below use $\beta\le1$.

### 8.2 What the STLs encode

* All edges equal $L$ (scale 10 mm $=l_q$); every tetryon closes; bonded faces coincide (2 per quark, 8 per nucleon).
  The only overlap is 0.03 mm (0.3% of $l_q$), in two proton–neutron tetryon pairs of the deuteron.
* Vertex 1 of each facet is the E apex; vertices 2, 3 are the N/S corners. Matched against the preview image: every sampled
  cell for quarks and leptons, 101 of 104 for the two nucleons.
* **Charge is not in the STLs.** Neutral, positive and negative tetryons are the same file; so are electron, positron and both neutrinos.
  Charges were read from the preview, then completed using the tetryon make-up and opposite charge across bonds. The last
  hidden faces follow from the lepton plates (the six inner faces are alike) and the baryon plates (fans of 10+/1− for the proton,
  7+/4− for the neutron). Every particle now has exactly one pattern.

### 8.3 Pair energies (units of $k=8.66$ keV)

| Assembly | electric | + circulation ($\beta=1$) | + N–S at equal self-energy ($\gamma^2=0.469$) |
|---|---|---|---|
| neutral tetryon | −6.26 | −6.71 | −12.37 |
| charged tetryon | +14.06 | +15.40 | +10.38 |
| up | +37.0 | +37.9 | +25.4 |
| down | −4.97 | −5.64 | −18.6 |
| electron | +114.2 | +118.5 | +100.0 |
| neutrino | −16.6 | −16.6 | −36.3 |
| proton | +43.9 | +44.5 | +8.6 |
| neutron | −44.0 | −44.7 | −81.0 |
| deuteron | −16.1 | −16.0 | −87.6 |

* **The up quark's [10-2] pattern ties with three others for the lowest of the 66 patterns with its charge** (electric). An earlier version called
  it the single lowest; the tie had been hidden by rounding. With the N–S term at $\gamma^2=0.469$ it is the single lowest; 4th with circulation alone. The down quark's is 69th of 495 electrically and 3rd of 495 with the N–S term.
* **The electron's PQs repel strongly if charge is treated as a classical substance**: 0.99 MeV of pair energy, 1.31 MeV with self-energy. This is
  not the electron's mass in the framework, which is 12 PQs = 0.497 MeV (section 10).
* **The deuteron is attractive but too weakly.** Proton–neutron coupling is −0.138 MeV (electric; −0.125 to −0.138 MeV over the cases
  run with $\beta\le1,\gamma\le1$). The measured binding energy is 2.22 MeV, at least 16 times larger. These terms alone do not give the nuclear force.

### 8.4 Populating the real fasciae ($n^2$ PQs each, fixed PQ size)

Pair energy per PQ, in $k$:

| | n=1 | 2 | 3 | 4 | 6 | trend |
|---|---|---|---|---|---|---|
| neutral tetryon, electric | **−1.565** | −1.464 | −1.446 | −1.439 | −1.434 | rises to planar limit ≈ −1.42 |
| neutral tetryon, $\beta=1$ | **−1.677** | −1.580 | −1.563 | −1.557 | −1.552 | rises to ≈ −1.54 |
| neutral tetryon, $\beta=1,\gamma^2=0.469$ | **−3.093** | −2.403 | −2.122 | −1.971 | −1.814 | rises |
| electron, electric | +9.516 | +4.488 | +2.681 | +1.737 | | falls |
| up, electric | +3.084 | +0.806 | −0.028 | −0.468 | | falls |
| down, electric | −0.414 | −1.067 | −1.327 | −1.468 | | falls |
| neutrino, electric | −1.382 | −1.335 | −1.352 | −1.366 | | falls after $n=2$, planar limit is lower |
| neutrino, $\beta=1,\gamma^2=0.469$ | **−3.027** | −2.346 | −2.078 | −1.936 | | rises to $n=4$ |
| down, $\beta=1,\gamma^2=0.469$ | −1.551 | −1.128 | −1.049 | −1.033 | | rises to $n=4$; larger $n$ untested |

**The neutral tetryon selects $n=1$**, without fitting: a neutral tetryon with more PQs has higher energy per PQ than the same PQs arranged as
$n=1$ tetryons. It needs $\beta\lesssim5$ and disappears if circulation dominates. It comes from the rhombic field and real apex orientations.

**No rule covers all particles.** The electron always lowers its energy per PQ by growing, opposite to the framework's count of 1. Nothing
here singles out 625. A missing principle is still required for charged leptons and baryons.

## 9. Charge polarity opposed on opposite faces

Code: `run_two_sided.py STL_DIR check|particles|levels`; output: `results_two_sided.txt`. Electric term only. The rule can be read in three ways:

* **T, label:** the PQ has one true charge $sq_Q$, and the opposite sign is how its circulation looks from behind. This is sections 1–8.
* **D, two charged faces:** $+sq_Q$ on the outer face and $-sq_Q$ on the inner, a thickness $t=0.01L$ apart (as in the `planck_quoin` CAD
  file). Ordinary electrostatics; each PQ has zero net charge.
* **V, seen polarity:** each PQ acts with the sign of the face turned towards the other: $U_{ij}=s_is_j\eta_{ij}\eta_{ji}kG^E_{ij}$, $\eta=\pm1$.

### 9.1 Far field against the Coulomb plates

Electron–proton $U R/(kL)$ over 48 directions. Coulomb's law with nett charges −12 and +12 requires −144.

| | mean at $R=40L$ | range |
|---|---|---|
| T | −144 | −145.4…−142.6 |
| D | 0 | 0 ($<10^{-7}$) |
| V | +1.8 | −18…+30, sign depends on direction |

**Only T reproduces the Coulomb plates.** In D a proton and an electron do not attract. In V they attract or repel depending on orientation.
Under D, "nett charge ±12" would produce no force, so the nett-charge counting itself loses its meaning.

### 9.2 Assemblies

| | T pair ($k$) | D pair ($k$) | V pair ($k$) | T total (keV) | D total (keV) |
|---|---|---|---|---|---|
| neutral tetryon | −6.26 | −0.004 | −6.26 | 54 | 9.4 |
| up | +37.0 | +0.013 | +35.6 | 646 | 28.3 |
| down | −4.97 | +0.001 | +17.0 | 283 | 28.2 |
| electron | +114.2 | +0.038 | +57.6 | 1315 | 28.5 |
| neutrino | −16.6 | +0.006 | +5.9 | 182 | 28.2 |
| proton | +43.9 | +0.07 | +104 | 1357 | 85 |
| neutron | −44.0 | +0.06 | +89 | 596 | 85 |
| proton–neutron coupling | −138 keV | +0.03 keV | −153 keV | | |

* **D gives the electron little classical field energy** (28.5 keV; 225 keV if $t=0.1L$), since the field is confined between the faces.
  It also removes the binding: tetryon pair energy is about −0.03 keV and the deuteron is not bound.
* **V** makes nucleons strongly self-repelling, and puts the framework's own patterns high in energy (up 57th of 66, down 385th of 495).

### 9.3 Populations ($n=1,2,3,4$; pair energy per PQ, $k$)

| | T | D | V |
|---|---|---|---|
| neutral tetryon | **−1.565**, −1.464, −1.446, −1.439 | −0.0009, −0.0010, −0.0011, −0.0012 | same as T |
| electron | +9.52, +4.49, +2.68, +1.74 | +0.0032, +0.0010, +0.0002, −0.0002 | +4.80, +2.09, +0.87, +0.29 |
| neutrino | −1.38, −1.34, −1.35, −1.37 | +0.0005, −0.0004, −0.0008, −0.0010 | +0.49, −0.42, −0.54, −0.67 |
| up | +3.08, +0.81, −0.03, −0.47 | +0.0010, −0.0025, −0.0038, −0.0044 | +2.96, +0.61, −0.13, −0.57 |
| down | −0.41, −1.07, −1.33, −1.47 | +0.0001, −0.0030, −0.0041, −0.0047 | +1.42, +0.05, −0.60, −0.89 |

Under D nothing selects $n=1$, and differences are below 0.1 keV per PQ. V keeps the tetryon's $n=1$ but no other. Opposed faces are therefore
not the missing principle.

### 9.4 Checks

D kernel converged to $5\times10^{-5}$ between the two finest quadratures; its self-energy is 7% below the ideal parallel-plate value, as expected from
edge fringing. The T column reproduces section 8.

## 10. Rest energy is the PQ tessellation, not the charge field

Correction from the framework's side: **charge is the topology of the quantum rotors (which way the PQs circulate and face), and rest
mass-energy is the number of tessellated inductive PQs (the surface area).** Charge is not a substance with an energy of its own.

| | PQs | $N\epsilon_{PQ}$ ($\epsilon_{PQ}=41.378$ keV) | measured |
|---|---|---|---|
| electron | 12 | 0.4965 MeV | 0.5110 MeV (2.8% higher) |
| proton | 22,500 | 931.0 MeV | 938.3 MeV (0.8% higher) |
| ratio | 1875 | 1875 | 1836.2 |

**Where the error was.** Sections 1–9 put a classical charge $e/12$ on each PQ and integrated Coulomb's law between and within all twelve:
$e^2/(4\pi\varepsilon_0L)=1.247$ MeV sets the scale, giving 0.989 MeV (pairs) + 0.326 MeV (self) = 1.315 MeV. The integral is right, but comparing it with
the rest energy (the "2.6 times") assumed that charge stores energy in addition to the PQs. The framework does not say that.

**What follows.**

1. $E_{rest}=N\epsilon_{PQ}$. $J_{ij}$ inside a particle cannot be added to it; at most it describes how that energy is shared.
2. The Coulomb plates then apply **between** particles (nett charge). Coulomb's law cannot also hold unchanged between the PQs **inside** one:
   bringing twelve $-e/12$ PQs together against it would take 0.989 MeV, twice the electron's whole rest energy.
3. So the internal energies and population trends in sections 3–9 are results for classical charges placed on the PQ geometry. They are not
   established for the framework, **including the neutral tetryon's preference for $n=1$**.
4. With $E=N\epsilon_{PQ}$ alone, energy per PQ is the same for every population, so energy does not select 1 or 625. The selection rule has to come
   from the rotor topology or the inductive coupling, whose internal form is not yet given.
