# Separated first-row gluing

Date: 2026-10-12. Status: new actual SU(3) deduction, pending independent review. This argument uses the established local covariant Schur and Clifford-orbit estimates, a fully anisotropic internal upper trial, and elementary Casimir confinement. It does not require a sharp fully anisotropic internal lower remainder.


Subsequent result in the same batch: [fixed third-row threshold gluing](fixed-third-row-threshold-gluing.md) removes the first-row separation condition below. This independent proof remains useful because it uses only a rough complementary gap and the internal upper envelope.

## Result

There is a fixed constant $m_0$ such that the following holds. Let $\lambda$ run through dominant labels on either Spin(9) weight lattice, put

$$
n=\lambda_1,\qquad b=\lambda_2,\qquad m=\lambda_3,
$$

and assume

$$
\boxed{m\ge m_0,\qquad \frac{n}{(1+b)(1+m)}\longrightarrow\infty.}
\tag{1}
$$

The fourth row is arbitrary between zero and $m$. For either prescribed conjugation sign, let $H$ denote the ordinary signed restriction or the exact positive-superspin signed restriction at this label, and let $\tau$ denote its own exact essential threshold. For every sufficiently late member of (1),

$$
\boxed{\inf\sigma(H)=\tau,\qquad
\sigma(H)\cap(-\infty,\tau)=\varnothing,\qquad
\ker(H-\tau)=\{0\}.}
\tag{2}
$$

The constants are independent of the particular sequence in (1). Equivalently, one can impose a sufficiently large fixed lower bound on the ratio in (1), together with a sufficiently large first row. No equality between ordinary and superspin thresholds is asserted.

This includes every family with fixed lower rows and sufficiently large third row, as the first row tends to infinity. It lies outside the compact-cone theorem when $m/n\to0$. It excludes only energies at or below the relevant sector threshold; the point spectrum above it remains open.

## Uniform energy envelope

The [fully anisotropic SU(2) Gaussian upper](full-anisotropic-su2-remainder.md) proves

$$
e_2(a,b,c)\le F(a,b,c)+C\frac{(1+a)^{2/3}}{(1+b+c)^{1/3}},
\qquad a\ge b\ge c\ge0,
\tag{3}
$$

with fixed fermionic shifts and the required physical signs. The classical estimate $F(a,b,c)\le C[a(b+c)]^{2/3}$, together with the fixed-label shifts, gives an actual signed channel upper envelope

$$
0<\tau\le A,
\qquad
A=C_A[(1+b)(1+m)]^{2/3}.
\tag{4}
$$

Increase the fixed $C_A$ once so that (4) also bounds every ordinary constituent threshold of an exact superspin multiplet and every bounded neighboring label used below. The parity seeds cover both lattices and either sign as in the existing threshold construction. Their bounded row shifts do not require separation between lower rows. The exact channel branching admits these bounded-shift internal triples with a sufficiently large relative harmonic degree when $n\gg b$.

Set

$$
G=n^{2/3},\qquad R_n=(AG)^{1/2}.
\tag{5}
$$

Assumption (1) is precisely sufficient for

$$
A/G\longrightarrow0,\qquad A\ll R_n\ll G.
\tag{6}
$$

The choice of $m_0$ will depend only on fixed fermion and geometric constants. In particular, all thresholds under discussion are bounded below by one fixed positive number $e_*>0$.

## Core

The angular Casimir bound for the full ordinary type gives

$$
T\ge\frac{(n-D)^2}{2|X|^2},
\qquad \|V_F(X)\|\le C_F|X|,
\qquad V_4\ge0,
\tag{7}
$$

where $D$ bounds the finite fermionic angular shift. Thus, on the full supported form domain in $|X|\le2R_n$,

$$
q_H[u]\ge
\left[\frac{(n-D)^2}{8R_n^2}-2C_FR_n\right]\|u\|^2.
\tag{8}
$$

Since $R_n/G\to0$, the negative term is negligible compared with $n^2/R_n^2$; this follows from $R_n^3/n^2=(R_n/G)^3\to0$. Moreover $n^2/(R_n^2 A)=G^2/A^2\to\infty$. Hence (8) exceeds every energy in $[0,A]$ by a fixed positive multiple of $n^2/R_n^2$ for all sufficiently late labels. The same bound holds on the finite ordinary support of a superspin multiplet, with a larger fixed $D$.

## Internal gap and angular trade

The [color-uniform SU(2) confinement inequality](charged-su2-semiclassical-lower.md#coercivity-before-the-gauss-restriction) implies, for a sufficiently large fixed $B_*$,

$$
H_2|_\mu\ge c\mu_1^{2/3}-C
\quad\text{whenever}\quad \mu_2\ge B_*.
\tag{9}
$$

Indeed, its lower form $\frac14\|\nabla u\|^2+c_0\int |B||u|^2$ combines with the angular Casimir inequality to give the minimum of $c\mu_1^2/|B|^2+c_0|B|$. No bound on the color representation is used. Increasing $m_0$ ensures that every vacuum channel below has $\mu_2\ge B_*$.

In the scalar-vacuum channel, the exact harmonic tensor support, with the fixed center fermion shift included, gives

$$
\mu_2\ge m-C_0,\qquad
\mu_1+\ell\ge n-C_0.
\tag{10}
$$

Consequently every channel with $\ell<n/4$ obeys $H_2\ge cG$, after increasing the first-row onset. Its energy excess over every ordinary threshold in (4) is at least $gG$, by (6). On the other channels the center angular kinetic form on $r\asymp R$ is at least $c n^2/R^2$.

Let $\mathcal B$ be a fixed-size ordinary neighborhood of the target and let $\tau_0$ be its minimum exact signed threshold. Choose fixed small $\beta>0$ and put

$$
B_R=\beta\min\{G,n^2/R^2\},\qquad
\theta_R=B_R/(gG)\le1/2.
\tag{11}
$$

The commuting internal-energy and relative-harmonic decomposition proves

$$
\theta_R(H_2-\tau_0)+T_{\rm ang}\ge B_R.
$$

Therefore the entire unprojected physical slow form satisfies

$$
\boxed{q_s[f]\ge(1-\theta_R)q_2[f]
+\theta_R\tau_0\|f\|^2+B_R\|f\|^2.}
\tag{12}
$$

It is an operator form comparison on all admitted channels, including arbitrarily high internal energy. It assigns no invariant channel decomposition to a full interacting eigenvector. For one ordinary target, $q_2\ge\tau\|f\|^2$ makes (12) the bound $q_s\ge\tau+B_R$.

## Actual exterior complement

The [actual complementary-gap proof](actual-threshold-complement-gap.md) has a label-independent specialization:

$$
\boxed{QH Q\ge cR\quad (R\ge R_*).}
\tag{13}
$$

Here $Q$ is the complement of the same compactly cut covariant fast section on compatible slow-center Dirichlet annuli. To obtain (13), use the actual ungauged nonnegativity $q_2\ge0$ in that proof's exact kinetic/potential comparison, set its reference threshold to zero, and choose $\varepsilon=a$, $L=M/\sqrt R$. The dimensionless error is then $CM^2/(aR^3)$. The scalar vacuum gap, projection closeness, Gaussian tail, outer fast-region estimate, and domain preservation in that proof are unchanged. No occupation-dependent angular estimate is needed.

Since $R\ge c_0R_n\gg A$, (13) gives $QH Q-E\ge c'R$ uniformly for every $0\le E\le A$. Hence the parameter $h_R=1+E/(c'R)$ in the actual [restricted-input Schur estimate](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output) is bounded and tends uniformly to one. That estimate reads

$$
\mathfrak f_E[f]\ge(1-CR^{-3})q_s[f]
-E\|f\|^2-CR^{-2}\|f\|^2.
\tag{14}
$$

For an ordinary target set $E=\tau$. The error that must be absorbed by $B_R$ is at most $C(AR^{-3}+R^{-2})$. Uniformly over $R\ge c_0R_n$,

$$
\frac{AR^{-3}+R^{-2}}{B_R}\longrightarrow0.
\tag{15}
$$

For $R\le G$, use $B_R\asymp G$ and $R_n\to\infty$; for $R\ge G$, use $B_R\asymp n^2/R^2$ to bound the ratio by $C(A/(n^2R)+n^{-2})$. The same complementary-minimizer norm estimate as in the existing gluing theorem yields the actual full-norm exterior inequality

$$
q_H[u]-\tau\|u\|^2
\ge c\omega_n(R)\|u\|^2,
\qquad
\omega_n(R)=\min\{R,G,n^2/R^2\}.
\tag{16}
$$

## Ordinary global gluing

Fix the same invariant finite shape partition used for the previous SU(3) global theorem. Choose its geometric width first. The [regular singleton occupation bound](regular-singleton-occupation.md) gives

$$
q_H[u]\ge R\left[\frac{(m-16)_+}{C_\delta}-1\right]\|u\|^2.
\tag{17}
$$

Choose $m_0$ large enough that the bracket, also after all fixed ordinary constituent shifts, exceeds a fixed positive constant. Since $R\gg A$, this is a positive excess above every energy in (4). The noncommuting piece has lower bound $cR^4-CR$ and likewise dominates $A$. This order of choices is noncircular: geometric constants are fixed before $m_0$ and before the angular sequence.

Glue (8), (16), and (17) with the bounded-overlap invariant IMS partition. Every exterior localization error is $O(R^{-2})$, whereas

$$
\omega_n(R)R^2=\min\{R^3,GR^2,n^2\}\longrightarrow\infty
\tag{18}
$$

uniformly for $R\ge c_0R_n$. The core transition error is absorbed by (8). A strictly positive weighted comparison above $\tau$ follows. It excludes both subthreshold spectrum and a threshold eigenvector. The previously established essential threshold then gives the ordinary assertion (2).

## Exact superspin

Let $\tau$ now be the exact superspin/sign threshold, $\mathcal B_\kappa$ the ordinary support of $F_{256}\otimes V_\kappa$, and

$$
\tau_0=\min_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\qquad B=\max_{\lambda\in\mathcal B_\kappa}\tau^J_{\lambda,\chi},
\qquad \Delta=\tau-\tau_0.
\tag{19}
$$

The exact threshold relation gives $\tau_0\le B\le\tau\le A$. The ordinary result and the complete Clifford decomposition exclude eigenvalues at $E\le B$. A putative remaining eigenvector therefore has

$$
B<E\le\tau,\qquad E\ge e_*,\qquad
0\le\Delta\le A,\qquad
\delta_E:=\Delta/E\le A/e_*.
\tag{20}
$$

No smallness of $\delta_E$ and no asymptotic equality of these thresholds is assumed.

Apply the exact internal threshold-restoration identity to the raw coefficient in (12), as in [low-orbit energy barrier](low-orbit-energy-barrier.md#exact-superspin-restoration). With $\Pi$ the exact slow-superspin projector,

$$
q_s[f]\ge[\tau+B_R-\theta_R\Delta]\|f\|^2
-(1-\theta_R)\Delta\|(1-\Pi)f\|^2.
\tag{21}
$$

Since $\theta_R\Delta/B_R\le A/(gG)\to0$, (21) retains a fixed fraction of the barrier. The finite normalized eigencharge orbit and its Clifford average control the averaged leakage by the squared actual charge defect divided by $E$.

The [exact superspin square completion](superspin-threshold-gluing.md#uniform-absorption) therefore applies with $B_R$ in place of its rectangular barrier, and with

$$
a_R=CR^{-3},\quad \beta_R=C\delta_E R^{-6},\quad
c_R^0=CR^{-2},\quad c_R^1=C\delta_E R^{-5},\quad
d_R=C\delta_E R^{-3}.
\tag{22}
$$

All its absorptions hold uniformly. In fact $a_R+\beta_R+d_R\to0$, because $\delta_E\le C A\ll R$; and

$$
\frac{(a_R+\beta_R)E+c_R^0+c_R^1}{B_R}
\le C\frac{AR^{-3}+AR^{-6}+R^{-2}+AR^{-5}}{B_R}
\longrightarrow0
\tag{23}
$$

by (15). For the $\beta_RE$ term use $\delta_EE=\Delta\le A$, rather than the weaker product of separate bounds. The resulting local averaged inequality is

$$
D_R\ge c\omega_n(R)\,\mathbb E_I\|\eta_R\zeta_I\|^2
-C\delta_E J_R^{\rm loc},
\tag{24}
$$

where $D_R$ is the localized energy excess and $J_R^{\rm loc}$ is the ordinary cutoff-commutator density from that proof. Exact projection is used only for the internal threshold; the annular angular barrier is applied before that nonlocal projection.

The larger possible localization coefficient $\delta_E$ is harmless here. Uniformly for $R\ge c_0R_n$,

$$
\frac{(1+\delta_E)R^{-2}}{\omega_n(R)}
\le\frac{C(1+A)}{\min\{R^3,GR^2,n^2\}}
\longrightarrow0.
\tag{25}
$$

At $R_n^2=AG$, the first two denominators are $(AG)^{3/2}$ and $AG^2$; both dominate $1+A$, and $n^2=G^3$ does as well. Core, singleton, and noncommuting margins also dominate the additional $O((1+\delta_E)R^{-2})$ cutoff cost. Thus the exact finite-orbit IMS identity contradicts any nonzero eigenvector in (20), including $E=\tau$.

The exact superspin essential spectrum is already $[\tau,\infty)$, and the ordinary lower bound excludes its zero edge. Its subthreshold spectrum would therefore consist of eigenvalues, which have just been excluded. This proves the remaining part of (2).

## Boundary

This theorem adds a strongly separated-first-row region to the compact-angular-cone nonbinding result. Its proof deliberately uses only the upper envelope $A=o(n^{2/3})$, a sufficiently high fixed third row, and the existing actual local operator estimates. It leaves the intermediate region $m/n\to0$ with $n$ not large relative to $bm$, small fixed third rows, and every energy above the corresponding threshold open. No positive eigenvalue at a new rank or counterexample rank has been established.
