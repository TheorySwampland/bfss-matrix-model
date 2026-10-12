# High-spin exterior barrier

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and [STATUS.md](../STATUS.md) were read in full. Status: exact channel inequality and full-operator extraction comparison, pending independent review. The subsequent [ordinary rectangular exclusion theorem](rectangular-global-gluing.md) now proves the nonbinding conclusion for all sufficiently large ordinary rectangles. The direct norm-loss argument and targets below record the earlier obstruction; the completed proof uses the actual complementary gap and charge-map Schur cancellation.

## Result

For the ordinary four-row rectangle $\lambda^{(k)}=(k,k,k,k)$, every exact scalar $2+1$ channel coefficient has relative orbital degree at least $k-8$. Consequently its actual slow channel form satisfies

$$
\boxed{
q_s[f]\ge\tau_k\|f\|^2+
\frac{(k-8)_+((k-8)_++7)}{2\mu}
\int\frac{|f(B,r,\widehat r)|^2}{r^2}\,dB\,r^8dr\,d\widehat r,
\qquad \mu=\frac23.
}
\tag{1}
$$

Here $\tau_k$ is the exact ordinary $2+1$ essential threshold, not its leading semiclassical approximation. All allowed internal SU(2) types and Clifford polarizations are included. An actual extracted coefficient need not lie in one chosen internal eigenstate.

There is also an improved comparison with the actual SU(3) form. Let $\Psi$ be supported in a fixed sufficiently small invariant $2+1$ tube and a relative-center annulus $R\le r\le2R$. Put $n=\|\Psi\|$, $E=q_3[\Psi]$, and let $f=T_{\rm cov}\Psi$ be contraction with the covariant fast line from [covariant-fast-moment.md](covariant-fast-moment.md). Then, uniformly for $R\ge R_0$,

$$
\boxed{
q_s[f]^{1/2}\le(1+CR^{-3/2})\sqrt E+CR^{-1}n,
\qquad
\|f\|^2\ge n^2-CR^{-1}(E+n^2).
}
\tag{2}
$$

The constants may depend on the fixed tube. In contrast to the earlier scalar-center extraction, there is no fixed tube-width loss in (2). The extraction preserves the exact ordinary rotation type.

Combining (1) and (2) gives a full-operator lower comparison stated explicitly below. It does **not** prove a positive barrier above $\tau_k$ for the full Hamiltonian. The discarded-norm loss costs $\tau_k E/R$, much larger than $k^2/R^2$ in the high-spin regime. Removing that loss requires a threshold-relative estimate on the occupied complement and a controlled Schur correction. The existing leading-coefficient theorem supplies neither estimate at the required precision.

## Exact channel angular term

The slow physical Hilbert space consists of the physical SU(2) block, the nine-dimensional relative center, and its sixteen real center fermions. The block coordinates comprise three spatial vectors. At a generic fixed internal bosonic tuple, their pointwise spatial stabilizer is $\operatorname{Spin}(6)$. Fix relative harmonic degree $\ell$. Its restriction to Spin(6) has largest first orthogonal weight at most $\ell$.

The combined internal-plus-center slow Clifford module has four colors. Each one-color module is $44\oplus84\oplus128$, whose largest first weight is 2. Thus the full slow Clifford module contributes at most 8 to the first Spin(6) weight. Every stabilizer type in the degree-$\ell$ slow fiber therefore has first weight at most $\ell+8$.

Repeated orthogonal interlacing from Spin(9) through Spin(8), Spin(7), and Spin(6) shows that every Spin(6) component of $V_\lambda$ has first weight at least $\lambda_4$. One can see the relevant chain directly: in successive highest weights $\mu$, $\nu$, and $\zeta$,

$$
\lambda_4\le\mu_3\le\nu_2\le\zeta_1.
$$

Frobenius reciprocity on the generic three-vector orbit then gives

$$
\ell+8\ge\lambda_4.
\tag{3}
$$

The rank-deficient internal tuples are a measure-zero set and do not enlarge the $L^2$ representation content. Gauge restriction likewise only removes components. The Clifford representation and branching convention are the ones already used in [singleton-threshold.md](singleton-threshold.md) and [sector-extension.md](sector-extension.md).

For $\lambda=(k,k,k,k)$, put $\ell_k=(k-8)_+$. The center angular Laplacian has eigenvalues $\ell(\ell+7)$, so its quadratic form is at least

$$
\frac{\ell_k(\ell_k+7)}{2\mu}\int r^{-2}|f|^2.
$$

The remaining radial kinetic form is nonnegative. By definition of the exact channel threshold, every internal type appearing in the total $\lambda$ channel has internal energy at least $\tau_k$. Decomposing in internal type and relative harmonic degree proves (1). No approximation of the internal spectrum is used.

For a three-row rectangle, condition (3) alone gives no growing orbital lower bound. Its leading optimal channel may carry large relative angular momentum, but other allowed internal types can trade internal energy against orbital degree. Applying (1) with $k$ in that case would require a separate quantitative estimate of that trade. The four-row formulation avoids this additional assumption.

## Covariant extraction estimate

Use the exact intrinsic slice with physical slow internal matrices $B$, center separation $r\asymp R$, and rescaled fast coordinate $t$. Write $u$ for the unitary slice representative of $\Psi$. The charge extraction formula established in [weighted-covariant-charge-defect.md](weighted-covariant-charge-defect.md), before adding any external cutoff source, gives

$$
S_\alpha T_{\rm cov}u-T_{\rm cov}Q_\alpha u
=F_{\alpha,R}(u),
$$

with

$$
\|F_{\alpha,R}(u)\|
\le CR^{-3/2}\left\|
\left(\sum_{i<j}|[B_i,B_j]|^2\right)^{1/2}\Psi
\right\|
+CR^{-1}n+CR^{-3/2}\sqrt E.
\tag{4}
$$

All moving-slice, bra-derivative, density, and longitudinal terms are included in (4). A localized vector is treated as the input itself; an additional cutoff commutator is absent when its defining cutoff is constant on that input's support. With an IMS partition, the standard cutoff source is accounted for separately.

On the fixed tube, the proved pointwise comparison is

$$
\sum_{i<j}|[B_i,B_j]|^2\le C V_4(X).
\tag{5}
$$

Moreover $|X|\asymp R$ and the actual Yukawa matrix obeys $\|V_F(X)\|\le C|X|$. Positivity of the ambient kinetic term gives

$$
\int V_4(X)|\Psi|^2\le E+CRn^2.
\tag{6}
$$

Combining (4)–(6) yields the homogeneous bound

$$
\|F_{\alpha,R}(u)\|
\le CR^{-3/2}\sqrt E+CR^{-1}n.
\tag{7}
$$

The contraction has norm at most one. Minkowski's inequality in the direct sum of sixteen charge spaces, together with $q_s=16^{-1}\sum_\alpha\|S_\alpha f\|^2$, proves the first inequality of (2).

For the norm, let $P_\alpha$ be one exact frozen-charge kernel projection. The existing quantitative concentration estimate is

$$
\|(1-P_\alpha)u\|
\le CR^{-1/2}(\sqrt E+n).
$$

The covariant projection differs from it by the normalized internal commutator:

$$
\|(P_{\rm cov}-P_\alpha)u\|
\le CR^{-2}
\left\|
\left(\sum_{i<j}|[B_i,B_j]|^2\right)^{1/2}\Psi
\right\|.
$$

Equations (5)–(6) bound this by $C(R^{-2}\sqrt E+R^{-3/2}n)$. Adding the two estimates and using the orthogonality of the fiber projection proves the second inequality of (2). The argument is valid on the form domain by the same core approximation as the underlying charge-defect theorem.

## Full annular inequality

Set

$$
\beta_k=\frac{\ell_k(\ell_k+7)}{2\mu},
\qquad
B_{k,R}=\tau_k+\frac{\beta_k}{4R^2}.
$$

The factor four uses only $r\le2R$ on the preserved slow support. Thus $q_s[f]\ge B_{k,R}\|f\|^2$. Choose one constant $C$ large enough for (2) and put

$$
a_R=1+CR^{-3/2},\qquad b_R=CR^{-1},\qquad h_R=CR^{-1}.
$$

For every $\varepsilon>0$, (2) and the elementary inequality $2a_Rb_Rn\sqrt E\le\varepsilon a_R^2E+\varepsilon^{-1}b_R^2n^2$ imply

$$
\boxed{
q_3[\Psi]\ge
\frac{B_{k,R}(1-h_R)-(1+\varepsilon^{-1})b_R^2}
{(1+\varepsilon)a_R^2+h_RB_{k,R}}
\,\|\Psi\|^2.
}
\tag{8}
$$

Equation (8) is an unconditional inequality for the actual localized full form, using the exact channel threshold and exact orbital barrier. A negative numerator merely gives a trivial lower bound. No scalar effective interaction or $r^{-7}$ assumption enters it.

The obstacle is visible before choosing $\varepsilon$. For $n=1$, the exact intermediate inequality reads

$$
B_{k,R}(1-h_R)
\le(a_R^2+h_RB_{k,R})E+2a_Rb_R\sqrt E+b_R^2.
\tag{9}
$$

The term $h_RB_{k,R}E$ comes from the discarded fast norm. Since $\tau_k\asymp k^{4/3}$, a state near the channel threshold pays an error of order

$$
\frac{\tau_kE}{R}\asymp\frac{k^{8/3}}R.
$$

Its ratio to the desired angular term $k^2/R^2$ is $k^{2/3}R$. It is already large at $R\asymp k^{1/3}$ and increases with separation. Increasing $R$ therefore does not turn (8) into a lower bound strictly above $\tau_k$. This is a limitation of the comparison, not evidence that the true exterior barrier is absent.

The remaining additive charge error also produces a term $\sqrt E/R$ when estimated by Cauchy–Schwarz. At very large $R$ this decays more slowly than the angular barrier. An exact form comparison must use the charge-square cancellation or the complementary resolvent, rather than treating every extracted charge error by its norm.

## Retained principal cancellation

The [principal averaged-square identity](principal-slow-fast-square.md) retains the center kinetic form and fast occupation:

$$
q_0[u]\ge q_2^{\rm ung}[u]+q_{\rm center}[u]
+(1-\epsilon)R\langle H_f\rangle_u
-C\epsilon^{-1}R^{-2}\|u\|^2.
\tag{10}
$$

The averaged cross term is linear in fast creation and annihilation operators. Pairing each creation term with its adjoint gives a form bound proportional to $\|u\|\|\mathcal N_b^{1/2}u\|$, without an added vacuum constant. Absorption into the positive fast occupation is what yields the $R^{-2}$ error in (10).

Thus the principal supersymmetric square itself does not erase an angular barrier of order $k^2/R^2$. The error in (10) has a fixed coefficient and is negligible compared with that barrier at high $k$. The difficulty appears when replacing the occupied internal form by the **exact** physical threshold and restoring the full slice remainder. The completed global leading-coefficient argument was allowed to discard the center form and an $o(k^{4/3})$ error; that loss is too large for the present comparison.

## Threshold-relative complement gap

The second estimate of (2) gives an actual lower bound on localized vectors in the kernel of extraction. If $T_{\rm cov}\Psi=0$, then

$$
\boxed{
q_3[\Psi]\ge(R/C-1)\|\Psi\|^2.
}
\tag{11}
$$

It is a statement on the genuine localized form subspace $\ker T_{\rm cov}$; it does not silently identify the nonlocal fiber projection with a boundary-preserving projection on a truncated physical tube. A Feshbach construction must still choose its projection/domain or reconstruction cutoff consistently.

Using (11) alone to obtain a positive complementary resolvent at $E\sim\tau_k$ requires $R\gtrsim\tau_k\asymp k^{4/3}$. It does not cover the much wider desired regime $R/k^{1/3}\to\infty$.

A more suitable estimate would retain the internal threshold in the occupied complement. Schematically, if $n$ fast quanta enlarge the allowed internal rotation and color labels, one needs control of the corresponding exact charged internal bottom $e_{k,n}$ of the form

$$
e_{k,n}\ge\tau_k-D_k n,
\qquad D_k=O(k^{1/3}),
\tag{12}
$$

with an appropriate positive fast-number convention and exact physical $n=0$ case. Combining (12) with a fast cost $cRn$ would give a gap $cR-D_k$ above the selected threshold when $R\gg k^{1/3}$. Large $n$ could instead use the nonnegativity of the internal Hamiltonian.

Equation (12) is not established. The charged internal semiclassical theorem gives a common leading coefficient when $n=o(k)$, but no error rate and no bound on the cost of changing the angular/color label by one occupied quantum. An error that is merely $o(k^{4/3})$ may be much larger than $R$ in the desired annulus. Treating that asymptotic as a threshold-relative fast gap would be invalid.

Fast occupation can also reduce the required relative angular degree by $O(n+1)$. Its associated loss in the angular energy is at most of the scale $k(n+1)/R^2$ while $n\ll k$. The positive fast cost $Rn$ can absorb that trade when $R^3\gg k$, which is precisely the geometric separation condition. This kinematic observation does not supply the missing exact internal estimate (12), nor the connection estimates for an occupied center bundle.

## Required full Schur estimate

The required control is weaker than proving an $r^{-7}$ potential. For example, a consistently defined channel projection $P$ with complement $Q$, an exact threshold-relative complementary gap, and the form bounds

$$
PHP\ge H_2+T_r-C R^{-3}(H_2+1)-CR^{-2},
$$

$$
PHQ[Q(H-E)Q]^{-1}QHP
\le C R^{-3}(H_2+1)+CR^{-2}
\tag{13}
$$

on the relevant internal spectral range would be enough. Equations (13) are stated as a sufficient target, not as results of this note. They would retain the exact internal bottom with a relative coefficient $1-O(R^{-3})$. For the rectangular channel they would imply an effective lower barrier with numerator

$$
\beta_k-C-C\tau_k/R,
$$

which is positive for large $k$ throughout $R\gg k^{1/3}$, since $\beta_k\asymp k^2$ and $\tau_k\asymp k^{4/3}$.

The powers in this target are tied to actual operator terms. The covariant frozen-charge defect is proportional to $R^{-3/2}[B,B]$, and the exact longitudinal remainder contains $R^{-3/2}t\,p_B$ in physical internal coordinates. Their squared sizes are controlled by $R^{-3}V_4(B)$ and $R^{-3}T_B$ when the fast moments and the complementary inverse are controlled. The diagonal fast excitation cost, the off-diagonal charge terms, and the Schur contribution must be combined before assigning a sign. The positive Born–Huang term by itself does not perform that combination; neither does a static determinant.

A proof of (13) additionally needs control of the internal spectral tail or uniform internal graph bounds. Form energy alone does not automatically bound every higher internal moment introduced by differentiating a channel projector. The existing high-type internal coercivity controls the first kinetic and quartic forms but is not an occupation-uniform Feshbach theorem at a growing exact threshold.

## Scope

The exact scalar channel barrier (1), the improved covariant comparison (2), the actual annular inequality (8), and the localized complement gap (11) are proved here from the current operator estimates. They do not establish $q_3\ge\tau_k+c k^2/r^2$ in the full exterior. The concrete missing ingredients are the exact threshold-relative occupied-channel gap and a full Schur estimate retaining the diagonal/off-diagonal cancellation. No attractive tail is assumed, and no exterior or global absence of positive eigenstates is asserted.
