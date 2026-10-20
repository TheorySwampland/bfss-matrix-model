# SU(4) low-child closed leaf

Date: 2026-10-20. Batch: 064. Status: a weighted low-child-energy suppression theorem for the actual positive SU(2) leaf column, and compact norm-continuous boundary values for its comparable-cone inverse-square product sandwich. The proof retains the complete low child spectrum and uses no SU(3) zero-energy limiting absorption principle. These deductions await independent review. The unit [entry](../ENTRY.md) was read in full.

## Actual child column

Let $H=H_3\ge0$ be the actual physical child Hamiltonian. Fix an actual positive SU(2) point energy $e>0$, including its full finite eigenspace and physical fermion and exchange restrictions. This construction is used only when that leaf exists. Put

$$
k=e+T_x,\qquad T_x=-\frac12\Delta_x,\qquad
x\in\mathbb R^9,\qquad r_x=\langle x\rangle.
\tag{1}
$$

Let $U$ be the actual normalized exterior child embedding, with its physical density, finite internal Gram normalization, and compact fast section. Use the prescribed smooth inner activation when viewing it as a global physical column; it is not normalized by division at a vanishing scalar cutoff. Its fixed collar source is retained.

The physical fast dressing of [opening threshold fast dressing](opening-threshold-fast-dressing.md), with the globalization described in [mixed positive threshold reference](mixed-positive-threshold-reference.md), gives

$$
U_{\mathrm d}(z)=U+V(z),\qquad
(H-z)U_{\mathrm d}(z)=U(k-z)+F_{\mathrm c}(z).
\tag{2}
$$

This is an asymmetric physical form identity. The actual fast inverse is available at $z=0$ after enlarging the fixed exterior. Write $V_0=V(0)$ and $F_0=F_{\mathrm c}(0)$.

For every prescribed finite range of weights, its established maps are

$$
\begin{aligned}
V_0 &:H_b^1(x)\longrightarrow L_{b+3/2}^2(\mathcal H_3),\\
F_0 &:H_b^1(x)\longrightarrow\mathcal Y_{b+5/2}^{(3)}.
\end{aligned}
\tag{3}
$$

Here the physical child weight is a proper radius $\beta=\langle B\rangle$, and $\mathcal Y_b^{(3)}$ is the corresponding charge-form dual. The fixed smooth inner collar and its actual source have the same maps for each fixed finite collection of weights. A sharp Dirichlet conormal source is not discarded; the smooth recut is the realization used in (2)--(3).

Choose a real $\eta\in C_c^\infty(\mathbb R)$ with

$$
\operatorname{supp}\eta\cap[0,\infty)
\subset[0,e_0],\qquad e_0\le\frac e2.
\tag{4}
$$

The filter may equal one at zero. It retains the entire child zero eigenspace and low continuum wherever it is nonzero.

## Gapped filter identity

Set

$$
T=\eta(H)U.
\tag{5}
$$

At the fixed dressing parameter $z=0$, (2) gives the exact form identity

$$
HU-Uk=F_0-HV_0.
\tag{6}
$$

Differentiate on a smooth physical source core:

$$
\frac{d}{ds}
\left(e^{sH}\eta(H)Ue^{-sk}\right)
=
\left(e^{sH}\eta(H)F_0
-He^{sH}\eta(H)V_0\right)e^{-sk}.
\tag{7}
$$

The upper endpoint tends to zero in unweighted operator norm, because $U$ is bounded and the two spectral ranges are separated by $e-e_0>0$. Consequently

$$
\boxed{
T=-\int_0^\infty
\left(e^{sH}\eta(H)F_0
-He^{sH}\eta(H)V_0\right)e^{-sk}\,ds.}
\tag{8}
$$

The unbounded exponential occurs only beside the compact low-energy filter. It is therefore a bounded spectral multiplier in (7)--(8).

The actual smooth spatial functional calculus bounds
$e^{sH}\eta(H)$ from a weighted form dual to the weighted Hilbert space, and bounds $He^{sH}\eta(H)$ on the weighted Hilbert space, by

$$
C_b(1+s)^{N_b}e^{e_0s}.
\tag{9}
$$

These are smooth spectral estimates for the original nonnegative child; no child boundary resolvent is used. The massive free heat operator satisfies

$$
\|e^{-sk}\|_{L_b^2(x)\to H_b^1(x)}
\le C_b(1+s)^{N_b}(1+s^{-1/2})e^{-es}.
\tag{10}
$$

The only small-$s$ singularity is integrable. Equations (3), (9), and (10) make the integral in (8) converge in
$\mathcal B(L_b^2(x),L_{b+3/2}^2(\mathcal H_3))$.
The source term has the stronger gain $5/2$, while the dressing term has gain $3/2$. Thus

$$
\boxed{
\eta(H)U:L_b^2(x)\longrightarrow
L_{b+3/2}^2(\mathcal H_3).}
\tag{11}
$$

Taking the genuine weighted adjoint and composing gives

$$
\boxed{
\begin{aligned}
U^*\eta(H)&:
L_a^2(\mathcal H_3)\longrightarrow L_{a+3/2}^2(x),\\
U^*\eta(H)^2U&:
L_b^2(x)\longrightarrow L_{b+3}^2(x).
\end{aligned}}
\tag{12}
$$

Neither a fine energy cutoff nor holomorphic dependence of the dressing is needed for (11). The fixed spectral gap and the first graph heat smoothing suffice.

## Fixed dressing qualification

The same data imply the useful graph version

$$
\eta(H)U_{\mathrm d}(0):
H_b^1(x)\longrightarrow L_{b+3/2}^2(\mathcal H_3).
\tag{13}
$$

For example,

$$
\eta(H)U_{\mathrm d}(0)r_x^{5/4}:
H^1(x)\longrightarrow L_{1/4}^2(\mathcal H_3)
\tag{14}
$$

is bounded, with the actual weighted first graph understood.

There is no $5/2$ conclusion for the dressed low-energy column in (13). Its exact Sylvester defect is

$$
HU_{\mathrm d}(0)-U_{\mathrm d}(0)k
=F_0-V_0k.
\tag{15}
$$

Likewise, after adding the outer free center, a fixed child dressing obeys

$$
(H+T_y-z)U_{\mathrm d}(0)
=U(k+T_y-z)+F_0+(T_y-z)V_0.
\tag{16}
$$

The last term is retained. Formula (11) does not convert a fixed dressing into a total-energy dressing with a $5/2$ source.

## Comparable-cone endpoint

Now let

$$
L=H+T_y,\qquad T_y=-\frac12\Delta_y,\qquad
y\in\mathbb R^9,\qquad r=\langle y\rangle.
\tag{17}
$$

Extend $U$ and $T$ by the identity in $y$. Let $v\ge0$ be the actual interface coefficient
$v=\frac12|\nabla\theta(x,y)|^2$ outside the fixed compact core. The angular source partition is fixed, possibly narrow, and satisfies

$$
\operatorname{supp}v\subset
\{c_0\le |x|/|y|\le c_1\},\qquad
\sqrt v\le C_\theta\langle(x,y)\rangle^{-1}.
\tag{18}
$$

The constants may depend on that fixed transition. No smallness of $C_\theta$ is assumed. A bounded compact-core extension is allowed and is retained. In particular

$$
a(x,y)=r\sqrt v
\quad\text{and}\quad
r^{3/2}r_x^{-3/2}a(x,y)
\quad\text{are bounded multipliers}.
\tag{19}
$$

Define

$$
M=\eta(H)U\sqrt v,\qquad
P_0=rM=T a,\qquad
\alpha=\frac32.
\tag{20}
$$

The two useful instances of (11) are
$\beta^\alpha T\in\mathcal B$ and
$T r_x^\alpha\in\mathcal B$.
Using only the input cone in (19), they give

$$
\boxed{
\|\beta^\alpha P_0\|+\|r^\alpha P_0\|\le C.}
\tag{21}
$$

For the second term, write
$r^\alpha P_0=(T r_x^\alpha)(r^\alpha r_x^{-\alpha}a)$.
Thus, for the proper full product radius
$\varrho=(1+\beta^2+|y|^2)^{1/2}$,

$$
\|\varrho^\alpha P_0\|<\infty,\qquad
\|\varrho^\alpha M\|<\infty.
\tag{22}
$$

These are actual output moments. No cone support is assigned to $\eta(H)U$, whose child spectral filter is nonlocal. Also $P_0$ is not declared compact: it has not acquired an outer derivative.

## Energy-localized compact endpoint

Fix a compact parent energy interval $J$, and choose real
$F\in C_c^\infty(\mathbb R)$ equal to one on a neighborhood of $J$. Put

$$
P_F=rF(L)M
=\bigl[rF(L)r^{-1}\bigr]P_0.
\tag{23}
$$

The complete-product spectral calculus in [conic return compactness](su4-conic-return-compactness.md), equation (3), gives both
$rF(L)r^{-1}$ and its adjoint as bounded maps into $D(L)$. This uses the full child spectral theorem and the free outer Fourier multiplier; it does not require a child LAP.

Let $\Pi_N$ be a smooth compact physical configuration cutoff, equal to one for $\varrho\le N$ and zero for $\varrho\ge2N$. Equation (22) gives

$$
\|(1-\Pi_N)P_0\|\le C N^{-\alpha}.
\tag{24}
$$

The operator $[rF(L)r^{-1}]\Pi_N$ is compact. Its adjoint is
$\Pi_N[r^{-1}F(L)r]$, which has bounded local $H^2$ image on the fixed compact configuration region. Local ellipticity and Rellich compactness prove the assertion. Therefore

$$
\boxed{P_F\text{ is compact on the Hilbert spaces in (23)}.}
\tag{25}
$$

Indeed (24) approximates it in norm by the compact operators
$[rF(L)r^{-1}]\Pi_NP_0$.

## Product boundary sandwich

The nine-dimensional free critical estimate, followed by the complete child spectral theorem, supplies the selected bounded kernel

$$
Q^\pm(\tau)=
r^{-1}(L-\tau\mp i0)^{-1}r^{-1}.
\tag{26}
$$

Only its restriction to the child spectral band containing $\operatorname{supp}\eta$ is needed. On that band the free scalar parameter is $\tau-\lambda$, with $0\le\lambda\le e_0$. The free bound is uniform on the resulting compact parameter set, including zero. Its selected strong boundary continuity and adjoint reflection pass to the direct integral by domination.

Thus (26) is uniformly bounded and strongly* continuous on each physical boundary side for $\tau\in J$, on the required child band. This argument includes arbitrary zero multiplicity and the whole low continuum. It invokes no spectral regularity of $H$ at zero.

The near-energy part of the required sandwich is exactly

$$
M^*F(L)(L-\tau\mp i0)^{-1}F(L)M
=P_F^*Q^\pm(\tau)P_F.
\tag{27}
$$

By (25), this is compact and norm continuous in $\tau$. Uniform boundedness and strong continuity of the middle family suffice between compact endpoints; critical operator-norm continuity of (26) is not asserted.

For the off-energy part set

$$
r_\tau(L)=\frac{1-F(L)^2}{L-\tau},\qquad
Z=(L+1)^{-1/2}M.
\tag{28}
$$

The operator $Z$ is compact. In fact (22) approximates it by
$(L+1)^{-1/2}\Pi_NM$ with norm error $O(N^{-\alpha})$. The left factor
$(L+1)^{-1/2}\Pi_N$ is compact because its adjoint has a bounded local first-form image, and the physical BFSS form graph has local $H^1$ control.

The operator $(L+1)r_\tau(L)$ is uniformly bounded and norm continuous for $\tau\in J$, since $F=1$ near $J$. Consequently

$$
M^*r_\tau(L)M
=Z^*\bigl[(L+1)r_\tau(L)\bigr]Z
\tag{29}
$$

is compact and norm continuous.

Combining (27) and (29) proves the actual low-child conclusion

$$
\boxed{
\sqrt v\,U^*\eta(H_3)
(H_3+T_y-\tau\mp i0)^{-1}
\eta(H_3)U\sqrt v
\text{ is compact and norm continuous on each boundary side}.}
\tag{30}
$$

Its nonreal realization converges in norm to these selected boundary values. The proof applies on any fixed compact parent energy interval; no relation between $\tau$ and $e$ is required.

## Interface scope

The low-child factor has no corresponding fine spectral channel:
$\eta(k)=0$ because $k\ge e>e_0$.
Equation (30) therefore makes this entire low-child contribution a compact term in a spectral comparison with the positive fine leaf.

This does not replace the complete child by that leaf or prove the full coupled interface inverse. The positive child-energy window, the remaining deep products, the finite border, and the actual interface Gram stay in that problem. The result here isolates the previously uncontrolled low child-energy part, including zero and continuum, without assuming its own limiting absorption principle.
