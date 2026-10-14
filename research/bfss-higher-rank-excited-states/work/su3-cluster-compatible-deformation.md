# SU(3) cluster-compatible deformation

Date: 2026-10-14. Batch: 039. Status: a global SU(3) holomorphic common physical form, obtained by geometric assembly and the companion unbounded-child estimate. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note does not identify the deformed SU(3) essential spectrum or decide positive point spectrum.

## Required local input

The [global SU(2) physical form](su2-global-balanced-form.md) supplies a bounded correction to ordinary dilation, but a child inside a larger cluster is not separately gauge-singlet. The companion [ungauged child form](su2-ungauged-balanced-form.md) retains its unbounded color-angular momentum in the leading form and makes that estimate uniform on arbitrary spectator Hilbert spaces. The [nested binary form](nested-binary-balanced-form.md) uses it together with the full external fast metric and averaged external charge square.

The precise local input used here is the following. Fix a sufficiently small relative cone size $\epsilon>0$ and a finite fast cutoff $K$. In an intrinsic $2+1$ slice,

\[
X=C+B+Y_b,\qquad R=|C|>R_0,\quad |B|<\epsilon R,\quad |Y_b|<K,
\tag{1}
\]

retain the complete unreduced child and physical gauge action. The map

\[
\Psi_{b,s}(X)=e^sC+\Phi_s^{(2)}(B)+e^{-s/2}Y_b
\tag{2}
\]

is reconstructed equivariantly. Its full local physical form obeys an anchored bound

\[
|q_{b,s}[u]-q_{b,0}[u]|
\le C|s|\bigl(q_{b,0}[u]+C\|u\|^2\bigr)
\tag{3}
\]

with constants independent of the unbounded child size inside (1). The actual inner comparison is with the sum of the ungauged child form, horizontal center kinetic form and nonnegative full external fast form. It is not with a scalar external oscillator whose omitted metric costs $|B|^2/R$ on its vacuum. The companion estimate is the substantive nested-cancellation input; no fixed-child-cutoff exhaustion is substituted for (3).

The companion note proves this local estimate by grouping the full external charge square, controlling its noncommuting-child discrepancy by the child form with weight $R^{-1}$, and retaining all slow–fast kinetic coefficients. With that input, the construction below gives a global parameter-holomorphic coordinate deformation whose real pullback is unitary and whose complex physical form has the original global form domain. The gluing itself introduces no new unbounded supersymmetric cancellation error.

## Region at infinity

Let $\rho=|X|$, let $\mathcal C$ be the SU(3) commuting variety, and let $d_{ij}(c)$ be the three joint eigenvalue separations at a commuting tuple $c$. Fix nested small relative cone constants and fixed positive fast widths. All such choices are independent of $\rho$ and of the complex parameter.

There are three kinds of region outside a sufficiently large ball.

* A binary region has an isolated singleton with an external separation comparable to $\rho$, a child of size less than a fixed small multiple of that separation, and bounded external fast coordinate. Its intrinsic projector is the unique singleton maximizer of $\sum_i\operatorname{tr}(QX_i)^2$. The child is allowed to be arbitrarily noncommuting. Distinct narrow binary regions do not meet at a commuting configuration: two different small pairs would force all three separations to be small relative to $\rho$.
* A regular region is a fixed-width tube about commuting tuples with $\min d_{ij}\ge c\epsilon\rho$. On the normalized compact portion of this regular stratum, the commuting manifold has a uniform smooth normal neighborhood. Scaling gives a nearest-point projection $c=\pi(X)$ and $Y=X-c$ for $|Y|$ below a fixed width and sufficiently large $\rho$.
* On the remaining region, including transitions a fixed positive distance from the preceding low-potential sets, one has $V(X)\ge c_K\rho^2$.

Here is the potential argument for the last statement. On the unit sphere away from the commuting set, compactness gives a positive minimum of the quartic. Near its regular part with the stated gap margin, the normal Hessian has eigenvalues bounded below by a positive constant, so homogeneity gives $V\ge c\rho^2|Y|^2$. Near a binary stratum use its exact transverse slice: $Y_{b,e}=0$ and

\[
\Pi_{\mathfrak n}[X_e,X_j]=[C_e+B_e,Y_{b,j}].
\tag{4}
\]

The external adjoint map has lower bound $c\rho$, uniformly for $|B|<\epsilon R$, hence $V\ge c\rho^2|Y_b|^2$. If this fast coordinate is small, the point is covered by the binary region irrespective of child noncommutativity. At the binary-to-regular transition the child scale is comparable to $\rho$. If its own distance from commuting tuples exceeds a fixed width, its SU(2) quartic is at least $c_K\rho^2$. The binary polynomial comparison controls it by the full quartic, retaining the quadratic fast bracket. If that child distance is small, the point instead belongs to the regular normal neighborhood. A finite normalized cover and fixed-width partitions prove the assertion.

This does not use the false global estimate $V\gtrsim\rho^2\operatorname{dist}(X,\mathcal C)^2$ at every nested collision. A bounded noncommuting child is explicitly covered by the binary region, where that estimate would fail.

On the third region the linear fermion multiplier satisfies, for every $a>0$,

\[
\|V_F(X)\|\le C\rho\le aV(X)+C_{a,K}.
\tag{5}
\]

Thus the actual physical form controls its separate bosonic kinetic and quartic forms there, after a fixed scalar shift.

## Regular balanced map

In the regular normal neighborhood define

\[
\Psi_{r,s}(c+Y)=e^sc+e^{-s/2}Y.
\tag{6}
\]

The normal projection is intrinsic and equivariant under gauge, spatial rotation and color conjugation. On a normalized compact gap-margin set, its derivatives satisfy $D^m\pi=O(\rho^{1-m})$ for $m\ge2$. Consequently all map and pullback coefficient estimates needed below are uniform in the unbounded radius.

Use the exact normal-bundle horizontal derivative along $\mathcal C$. Fermi coordinates have orthogonal normal and horizontal blocks; the second fundamental form is $O(\rho^{-1})$. The physical gauge derivatives are imposed by the finite full fermion representation. Their inverse gauge metric is $O(\rho^{-2})$ on this gap-margin set. Exact density flattening contributes bounded inverse-radius coefficients. Thus the kinetic form differs from its slow-plus-flat-normal leading form by at most

\[
C_K\rho^{-1}(t_{\rm slow}+t_Y)+C_K\|u\|^2
\tag{7}
\]

in integrated form. This deliberately allows a fast kinetic error; it will be weighted before using cancellation.

The three root oscillators and the complete leading fermion term give a nonnegative $H_f(c)$. Their frequencies are comparable to $\rho$. The actual polynomial potential and Yukawa term have remainders bounded respectively by $C\rho|Y|^3+C|Y|^4$ and $C|Y|$. On the fixed-width tube,

\[
\rho^{-1}(T_Y+V_2(c,Y))
\le C\rho^{-1}H_f+C,
\qquad
\rho|Y|^3\le C_K\rho^{-1}V_2(c,Y).
\tag{8}
\]

The finite fermion estimate $\|V_F(c)\|\le C\rho$ proves the first inequality after retaining the full oscillator. It does not bound the unweighted separate expectations by the physical energy.

Under (6), the leading form is exactly $e^{-2s}t_{\rm slow}+e^sq_f$. All errors in (7)--(8), including their anchored parameter differences, have a small relative bound after increasing the exterior radius and a fixed additive constant. Combining before closure therefore gives the regular analogue of (3) on the actual physical compact core. This estimate includes every fast occupation, not just a vacuum compression.

## Vertical first-jet discrepancy

The binary slice condition is orthogonality to the scalar external separation. When the child commutes but is nonscalar, it is not the true normal condition for each individual external root. For example, an external root separation is $d=c\pm\beta$, while the binary fiber uses $e_c^\perp$. A true normal variation $Z\perp d$ decomposes into a binary slice variation and a vertical gauge variation,

\[
Z=Y_b+[w,c+B].
\tag{9}
\]

The binary map acts on these two terms with different weights. At a regular commuting tuple where the child is also in its balanced region, it gives

\[
D\Psi_{b,s}Z
=e^{-s/2}Z+(e^s-e^{-s/2})[w,c+B].
\tag{10}
\]

The extra term is a gauge-orbit tangent. Its relative size can be $|B|/R$, which is fixed on an overlap. Hence the unaligned ambient first jets of (2) and (6) do not agree. Treating their difference as quadratic in the fast coordinate would be incorrect.

Their normal components agree, and their values and derivatives along the commuting manifold are the common dilation. This suffices after an explicit gauge alignment on regular overlaps.

## Analytic gauge alignment

Let $c=\pi(X)$ in a regular overlap, and let $J_cw=i[w,c]$ be the tangent map from the orthogonal complement $\mathfrak m_c$ of the joint Cartan algebra to the gauge orbit. Its Gram operator satisfies

\[
J_c^*J_c\ge c_\epsilon\rho^2I_{\mathfrak m_c}.
\tag{11}
\]

For small $s$, solve for $\Omega_s(X)\in(\mathfrak m_c)_{\mathbb C}$ the finite-dimensional equation

\[
J_c^*\left(
\operatorname{Ad}_{\exp(i\Omega_s(X))}\Psi_{b,s}(X)-e^sc
\right)=0.
\tag{12}
\]

At $s=0$, $\Omega_0=0$ because $X-c$ is normal to the entire commuting manifold. The derivative in $\Omega$ at $Y=0$ is $e^sJ_c^*J_c$. The uniform inverse in (11), followed by a small fixed normal-neighborhood restriction, gives a unique small solution, holomorphic in $s$. Its real-$s$ value is Hermitian and gives a real unitary color rotation. The implicit equation is evaluated with the real source projection $c(X)$; no smooth spatial cutoff is evaluated at a complex argument.

Uniform differentiation gives

\[
|\Omega_s(X)|\le C_\epsilon|s|\frac{|Y|}{\rho},
\quad |D\Omega_s|\le C_\epsilon|s|\rho^{-1},
\quad |D^2\Omega_s|\le C_\epsilon|s|\rho^{-2}
\tag{13}
\]

on a fixed inner normal tube. Higher finite derivatives obey the corresponding scaled estimates. These are bundle estimates; no global labeling of the three eigenvalues or basis of $\mathfrak m_c$ is chosen. Uniqueness and the invariant equation ensure patching and symmetry equivariance.

Define the aligned map by the adjoint action in (12). Its derivative on a true normal variation is now exactly $e^{-s/2}Z$ at $c$: (10) has no remaining vertical part, while its normal component was already correct. Its tangential derivative is $e^s$. Therefore

\[
\begin{aligned}
|\widetilde\Psi_{b,s}(X)-\Psi_{r,s}(X)|
&\le C_{\epsilon,K}|s|\frac{|Y|^2}{\rho},\\
|D\widetilde\Psi_{b,s}-D\Psi_{r,s}|
&\le C_{\epsilon,K}|s|\frac{|Y|}{\rho},\\
|D^2\widetilde\Psi_{b,s}-D^2\Psi_{r,s}|
&\le C_{\epsilon,K}|s|\rho^{-1}.
\end{aligned}
\tag{14}
\]

Here the child radius is comparable to $\rho$ and the common inner normal tube is chosen narrow enough that the child cutoff is identically balanced there. The finite intrinsic chart derivatives then have scale $\rho^{-1}$, yielding (14) by Taylor's formula. This does not claim such a bound through a small child collision.

Choose the gauge alignment to be active only on this regular overlap, using an invariant parameter-independent cutoff on $\Omega_s$. It is the identity in the genuinely nested binary region. Where this cutoff changes in the normal direction, stay outside a smaller fixed normal width; (5) applies there. Slow ratio cutoffs have derivatives $O(\rho^{-1})$. Thus the cutoff does not require analyticity of an inverse coordinate map or alter the nested local theorem.

## Blending and its form cost

Choose a fixed smooth invariant partition of unity subordinate to the binary, regular and coercive regions, including one compact interior piece. On the compact and coercive pieces use ordinary dilation. Blend the corresponding ambient maps using that parameter-independent partition. At $s=0$ every map is the identity, and every commuting tuple has image $e^sc$. The corrections to ordinary dilation are bounded because the relevant fast widths and the child deformation correction are fixed. Map derivatives through the order needed for the form are uniformly bounded, and

\[
\|D\Phi_s-I\|_\infty\le C|s|.
\tag{15}
\]

For small real $s$, the global map is therefore a diffeomorphism by the contraction argument. Its inverse differential and Jacobian half-density are uniformly holomorphic for small complex $s$. Averaging is not needed to repair incompatible jets: all ingredients are already intrinsic and equivariant, and (14) is used before blending.

In a regular overlap, derivatives of the slow partition have scale $\rho^{-1}$, and their normal cutoffs are constant on the inner tube. Equation (14) therefore also bounds the difference between the blended map and the regular reference. The kinetic metric difference is at most $C|s||Y|/\rho$, and its half-density first-derivative coefficients have size $C|s|/\rho$. Its form contribution is bounded by

\[
C_K|s|\left[\rho^{-1}(t_{\rm slow}+t_Y)+\|u\|^2\right].
\tag{16}
\]

The potential difference is bounded by the polynomial derivative estimate

\[
|\nabla V(c+Y)|\le C(\rho^2|Y|+\rho|Y|^2+|Y|^3).
\]

Together with the first line of (14), it is at most $C_K|s|\rho|Y|^3$, plus smaller fixed-width terms. By (8), this also has a bounded physical form cost. The fermion difference is at most $C|s||Y|^2/\rho$. Consequently the blend changes the regular full form by

\[
|q_s[u]-q_{r,s}[u]|
\le C_K|s|\left[R_0^{-1}(t_{\rm slow}[u]+q_f[u])+C\|u\|^2\right].
\tag{17}
\]

At all remaining noncompact transitions, (5) controls the separate kinetic and potential forms. Uniform derivative bounds give the kinetic perturbation estimate there. Gauge equivariance and $\|D\Phi_s-I\|=O(|s|)$ give the exact relative quartic estimate proved in [uniform balanced geometry](uniform-balanced-geometry.md#full-quartic-control-from-equivariance). The linear fermion term is handled by (5). Compact transitions only contribute bounded coefficients and standard local kinetic form bounds.

## Global physical closure

Take a second invariant squared IMS partition, with each piece supported in one of the inner regions or the coercive transition. The real and complex kinetic metrics are uniformly bounded, and the partition has bounded derivatives. Its IMS remainder is a bounded scalar form; its parameter difference is $O(|s|)\|u\|^2$. Localize an actual physical compact-core vector and use the nested estimate (3), the regular estimate (7)--(8), the overlap estimate (17), and the coercive estimate (5). The undeformed IMS identity then gives

\[
\boxed{
|q_s[u]-q_0[u]|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr).
}
\tag{18}
\]

The separate fast kinetic and negative fermion expectations were only combined on this core before closure. Polarization and the original physical form norm extend (18) to the actual global domain. For sufficiently small complex $s$, the perturbation has relative bound below one, so the resulting forms are closed and sectorial on that common domain. Core holomorphy and locally uniform bounds give a holomorphic form family. For real $s$, it is the genuine unitary coordinate pullback under the single global map $\Phi_s$, not an arbitrary sum of local model operators.

The bounded correction $\Phi_s(X)-e^sX$ also gives a dense family of physical Gaussian-polynomial analytic vectors, exactly as in the rank-two construction. The corresponding resolvent matrix-element identity holds in a common sufficiently negative spectral region. Both forward complex Gaussian test families are total by the dimension-independent approximate-identity proof in [real SU(2) distorted pole](su2-real-distorted-pole.md#complex-gaussian-totality): this global map has the same uniform near-identity differential and fixes the origin. Extension of the resolvent identity through positive energies still requires a separate Fredholm and threshold analysis and is not part of (18).

## Scope

The new gluing issue is the vertical shear in (10). Explicit analytic gauge alignment resolves it; a literal equality of the unaligned ambient jets would not. Fixed-width transitions outside the low-potential set are controlled by the quartic, while arbitrary child noncommutativity remains inside the binary estimate. No child cutoff is exhausted, and no physical child singlet condition is imposed on an external fast spectator.

The full SU(3) conclusion uses specifically the companion nested-binary full-form theorem (3), rather than an exhaustion of the old compact-child result. Together the two derivations provide the global analytic physical realization (18). They make no claim that the real essential spectrum has been cleared, that positive embedded eigenvalues are absent, or that the original all-rank assertion is decided.
