# Selected root frozen heat

A frozen partial Coulomb supercharge admits a charged Dirichlet heat bound for an arbitrary selected root set. The retained color complement need not be a Lie algebra. All fermions remain in the operator, root mixing is allowed, and unrestricted buffer matrices can be charged to the retained color dimension. A common canonical scale, rather than a separate scale on each root, gives the perturbation estimate needed for this extension.

Let \(m\) be the selected real color dimension, \(f=N^2-1-m\) the retained color dimension, \(\rho\) the smallest selected center gap, and \(K\) the core background width. Under the radius and ellipticity hypotheses specified below, the result is

\[
\boxed{
\log Z_{\mathrm{frozen}}^D(\beta)
\le C_{\beta,p}N^2+
C_{\beta,p}\bigl[f+m(K/\rho)^{2p}\bigr]\log(\mathrm e+D),
\qquad 0<p<4.
}
\tag{1}
\]

In particular, \((K/\rho)^{2p}\log(\mathrm e+D)=O(1)\) gives the requested \(CN^2+Cf\log(\mathrm e+D)\) bound. A fixed small \(K/\rho\) alone does not imply that stronger bound through this argument.

This is a finite-dimensional frozen statement, including an original-coordinate Dirichlet domain. It is not an interacting or moving-chart comparison. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The proof uses the scalar coefficient and spinor moment from [robust spinor selection](robust-spinor-selection.md) and the rectangular domain lemma in [rectangular frozen soft domain](rectangular-frozen-soft-domain.md). The new arguments are the exact selected principal momentum, the common-scale perturbation bound, and the rank accounting for retained columns and buffer rows. They have not undergone independent review.

## Selected color plane

Use the real Hermitian color algebra \(\mathfrak g=\mathfrak{su}(N)\), with trace metric and bracket \([X,Y]_R=-i[X,Y]\), and put \(g=N^2-1\). Let \(C=(C_I)_{I=1}^9\) be a commuting tuple. Select any union \(E\) of its real root planes whose root lengths satisfy \(r_e\ge\rho>0\). Write

\[
F=E^\perp,\qquad m=\dim E,\qquad f=\dim F=g-m.
\tag{2}
\]

The selection can consist of arbitrary cell pairs with their color multiplicities. No bracket closure is assumed for \(E\) or \(F\).

For \(X\in\mathfrak g^9\), define the orbit map

\[
\mathcal G_X\xi=([\xi,X_I]_R)_I.
\]

On \(E\), let \(\mathsf R\) be the positive root-length operator, so that \(\mathcal G_C^*\mathcal G_C|_E=\mathsf R^2\). Define

\[
U=\mathcal G_C|_E\mathsf R^{-1},\qquad
H=E^9\cap\ker\mathcal G_C^*,\qquad
S=(\operatorname{ran}U)^\perp=H\oplus F^9.
\tag{3}
\]

Thus \(U:E\to E^9\) is an isometry,

\[
d_h:=\dim H=8m,\qquad
d:=\dim S=8m+9f=8g+f.
\tag{4}
\]

The full fermion module contains \(16g=2s\) Majoranas, where \(s=8g\). Consequently \(d=s+f\) for the full partial slice. This dimension mismatch is retained explicitly, rather than replacing the full module by independent rootwise fermion modules.

## Background and buffer

Let \(P\) be a projection commuting with all \(C_I\), such that every selected root lies in the core \(P\mathbb C^N\). Allow a background \(A\) satisfying

\[
A\in S,\qquad
\max_I\|P(A_I-C_I)P\|_{\mathrm{op}}\le K,
\qquad
\varepsilon:=K/\rho\le\varepsilon_0,
\tag{5}
\]

where \(\varepsilon_0\) is a sufficiently small numerical constant. No operator-norm bound is imposed on \(A_{PQ},A_{QP},A_{QQ}\), with \(Q=1-P\). All colors touching \(Q\) belong to \(F\).

Taking \(P=1\) gives the simpler condition \(\max_I\|A_I-C_I\|_{\mathrm{op}}\le K\). The intended core background \(A=b+Z_{\rm near}\), with \(b\) cell diagonal and \(Z_{\rm near}\) in retained near colors, lies in \(S\). At this frozen point the scalar reference slice is \(S\), even if a preceding representative construction used a different nearby horizontal condition.

## Exact frozen principal momentum

Put

\[
M_A=P_E\mathcal G_A^*U:E\longrightarrow E.
\tag{6}
\]

Because \(U\) and \(E\) are supported in the core, the buffer blocks make no contribution to (6). The nine-component commutator bound gives

\[
M_A=\mathsf R+D_A,\qquad
\|D_A\|\le6K,\qquad
\|M_A^{-1}\|\le(\rho-6K)^{-1}.
\tag{7}
\]

For \(p\in S\), solving the selected homogeneous Gauss equation gives

\[
\boxed{
T_Ap=p-UM_A^{-1}P_E\mathcal G_A^*p,\qquad
P_E\mathcal G_A^*T_Ap=0.
}
\tag{8}
\]

This is the exact frozen principal ambient momentum obtained from fixed-slice momentum \(p\), with the selected fermionic Gauss multiplier omitted from the definition of the principal coefficient. The omitted multiplier remains an actual term of the physical operator.

Since \(p\perp\operatorname{ran}U\),

\[
\boxed{
T_A^*T_A
=1_S+
(P_E\mathcal G_A^*|_S)^*
(M_A^{-1})^*M_A^{-1}
(P_E\mathcal G_A^*|_S)
\succeq1_S.
}
\tag{9}
\]

Moreover, \(T_A\) maps \(S\) bijectively onto
\(\ker(P_E\mathcal G_A^*)\): the latter space has dimension \(9g-m=d\), and the \(S\)-component of \(T_Ap\) is \(p\). Equation (8) is thus a cotangent parametrization of the exact selected horizontal plane. Position coordinates below remain in the fixed slice \(S\); they are not silently replaced by orthonormal coordinates in that horizontal plane.

For a fast momentum \(p\in H\), the buffer again drops out of \(P_E\mathcal G_A^*p\), and \(\mathcal G_C^*p=0\). Hence

\[
\boxed{
\|(T_A-1)|_H\|
\le\frac{6K}{\rho-6K}\le C\varepsilon.
}
\tag{10}
\]

There is no corresponding smallness assertion on \(T_A|_{F^9}\) when the buffer is unrestricted. Equation (9), which is all that the domain lemma needs for kinetic ellipticity, still holds on the whole slice.

## Frozen linear supercharge

Fix a real unit spinor \(v\). Let \(\mathcal D_v:\mathfrak g^9\to\mathfrak g\otimes\mathbb R^{16}\) be the kinetic Clifford contraction, and let \(\mathcal B_{v,A}:S\to\mathfrak g\otimes\mathbb R^{16}\) be the original supercharge multiplier linearized at \(A\). In the latter map, replace the bracket by

\[
[A_I,z_J]_R+[z_I,A_J]_R.
\tag{11}
\]

The conventional overall numerical factors are those of the earlier frozen Coulomb calculation. They are fixed independently of rank and center gaps. The gamma anticommutator gives

\[
\mathcal D_v^*\mathcal D_v=1_{\mathfrak g^9}.
\tag{12}
\]

Indeed, the Gram matrix of the nine real spinors \(\Gamma^Iv\) is the identity: its off-diagonal entries are expectations of real antisymmetric matrices.

In physical canonical coordinates \(q=\sqrt N\,z\), \(p=p_z/\sqrt N\), define

\[
\boxed{
\mathcal Q_{v,A}
=\theta^{\mathsf T}
\bigl(\mathsf A_{v,A}p+\mathsf B_{v,A}q\bigr),
\qquad
\mathsf A_{v,A}=\mathcal D_vT_A,\quad
\mathsf B_{v,A}=\mathcal B_{v,A}|_S.
}
\tag{13}
\]

All \(16g\) Majoranas \(\theta\) are retained. Equations (9), (12) give the exact ellipticity

\[
\mathsf A_{v,A}^*\mathsf A_{v,A}\succeq1_S.
\tag{14}
\]

The fast-only version restricts the canonical coordinate and momentum in (13) to \(H\), retaining the same full Majorana module. It has \(d_h=8m\) bosons and \(s=8g\) Majorana pairs.

An arbitrary constant multiplier linear in the Majoranas, including the frozen background commutator, can be added without changing the heat bound, as proved below. Neither version here includes the quadratic multiplier in \(z\), the fermionic Gauss multiplier, a slice density, or derivatives of the coefficients. Their contribution to the actual operator is a separate problem.

## One canonical scale

Use a single canonical scaling on the selected fast plane,

\[
Q=\sqrt\rho\,q,\qquad P=p/\sqrt\rho.
\tag{15}
\]

The coefficient of \((P,Q)\) is

\[
\mathcal C_{v,A,h}
=\bigl(\sqrt\rho\,\mathsf A_{v,A}|_H,\;
\rho^{-1/2}\mathsf B_{v,A}|_H\bigr).
\tag{16}
\]

Let \(\Pi_E\) project the fermion coefficient space onto the \(16m\) selected color Majoranas. The scalar-center fast coefficient is denoted by \(\mathcal C_{v,C,h}\); it takes values in this selected fermion space. Equations (10)–(11) imply

\[
\boxed{
\|\Pi_E\mathcal C_{v,A,h}
-\mathcal C_{v,C,h}\|
\le C K/\sqrt\rho=C\sqrt\rho\,\varepsilon,
}
\tag{17}
\]

uniformly in \(v,N\), the selected root set, and all ratios of its root lengths. For the multiplier estimate, projecting the commutator with a core-supported fast coordinate back to \(E\) removes the buffer blocks; the remaining background error is bounded by \(CK\).

The point of (15) is that it makes (17) a global operator-norm estimate even when the perturbation mixes different roots. Separate canonical scales attached to the two ends of a mixing coefficient would not give this estimate from a bare bound on \(K\).

## Spinor and hard reference

For each selected center direction \(u_e\), put

\[
a_e=1-|n\cdot u_e|.
\]

Choose \(n\in S^8\) by the inverse-moment selection in the earlier note, and choose a unit spinor \(v\) with \(v^{\mathsf T}\Gamma v=n\). For every fixed \(0<p<4\), the same \(n\) can satisfy

\[
a_e>0,\qquad
\sum_e w_ea_e^{-p}\le C_p m,
\qquad m=2\sum_e w_e.
\tag{18}
\]

It can be chosen from that note's predetermined \(O(N^2)\) menu. Only the numerical consequence (18) is needed here.

In the root-specific canonical normalization, the scalar coefficient is \(\sqrt{r_e}\,C_{v,e}\), with

\[
C_{v,e}^{\mathsf T}C_{v,e}\succeq a_e1.
\]

Passing to (15) multiplies its momentum and position columns by
\(\sqrt{\rho/r_e}\) and \(\sqrt{r_e/\rho}\), respectively. Since \(r_e\ge\rho\), this proves

\[
\boxed{
\mathcal C_{v,C,e}^{\mathsf T}
\mathcal C_{v,C,e}\succeq\rho a_e1.
}
\tag{19}
\]

The scalar physical frequencies are unchanged by canonical scaling: they are \(r_e(1\pm n\cdot u_e)\), each with multiplicity \(8w_e\). If \(\beta\rho\ge b_0>0\), (18) gives

\[
\sum_{j=1}^{d_h}
\log\coth\!\left(\frac{\beta\nu_j^0}{2}\right)
\le C_{p,b_0}m.
\tag{20}
\]

## Small singular sector

Write \(\delta\mathcal C=\Pi_E\mathcal C_{v,A,h}-\mathcal C_{v,C,h}\), and let \(P_0\) be the right singular projection of \(\mathcal C_{v,C,h}\) onto squared singular values below
\(16C^2\rho\varepsilon^2\), where \(C\) bounds (17). The constant \(\varepsilon_0\) is chosen so that \(16C^2\varepsilon^2\le1\). Equation (19) shows that only roots with \(a_e<16C^2\varepsilon^2\) can contribute. Equation (18) then gives

\[
r_0:=\operatorname{rank}P_0
\le C_pm\varepsilon^{2p}.
\tag{21}
\]

When \(K=0\), take \(P_0=0\) and \(L=1\) in the following argument. For \(K>0\), the scalar fast matrix has full column rank. Its inverse on its selected fermion range, extended by zero on the other fermion colors, is its Moore–Penrose inverse \(\mathcal C_0^\dagger\). Set

\[
\widetilde{\mathcal C}
=\mathcal C_0+\delta\mathcal C(1-P_0)
=L\mathcal C_0,\qquad
L=1+\delta\mathcal C(1-P_0)\mathcal C_0^\dagger.
\tag{22}
\]

The right singular cutoff gives \(\|L-1\|\le1/4\). Therefore the positive frequencies of
\(\widetilde K=\widetilde{\mathcal C}J_h\widetilde{\mathcal C}^{\mathsf T}\)
are bounded below by \(9/16\) times the ordered scalar frequencies. This follows from Hermitian min–max under the congruence
\(\widetilde K=LK_0L^{\mathsf T}\), including its zero fermion directions. In particular, their full logarithmic heat product is at most \(C_{p,b_0}m\).

The difference between the selected-row fast coefficient and \(\widetilde{\mathcal C}\) has rank at most \(r_0\). The associated skew frequency matrices differ in rank by at most \(2r_0\).

## Retained column and buffer row

The omitted fermion rows of \(\mathcal C_{v,A,h}\) have dimension \(16f\), even if their entries are arbitrarily large. Restoring them changes its skew frequency matrix in rank by at most \(32f\). To verify this bound, write a coefficient change as \(B\). The range of

\[
(C+B)J(C+B)^{\mathsf T}-CJC^{\mathsf T}
\]

is contained in \(\operatorname{ran}B+\operatorname{ran}(CJB^{\mathsf T})\), of dimension at most \(2\operatorname{rank}B\).

For the full partial slice, restore the \(9f\) weak position and \(9f\) weak momentum columns. The canonical symplectic form splits between the fast and weak phase spaces, so their contribution is simply
\(\mathcal C_wJ_w\mathcal C_w^{\mathsf T}\), of rank at most \(18f\). There is no mixed phase-space term in this identity, even though the Clifford rows overlap.

Thus the full skew frequency matrix \(K_A\) obeys

\[
\operatorname{rank}(K_A-\widetilde K)
\le 2r_0+50f.
\tag{23}
\]

Hermitian rank interlacing preserves at least
\(\max\{0,d_h-2r_0-50f\}\) ordered positive frequencies, bounded below by a tail of the controlled list of \(\widetilde K\). Pad the full bosonic frequency list to length \(d=d_h+9f\). There is a soft count \(R\) such that

\[
\boxed{
R\le \min\{d,\,2r_0+59f\},\qquad
\sum_{j=1}^{d-R}\log\coth\!\left(\frac{\beta\nu_j(A)}2\right)
\le C_{p,b_0}m.
}
\tag{24}
\]

The harmless numerical coefficients in (23)–(24) have not been optimized.

If \(P=1\) and the full background error is bounded in operator norm, the entire fast coefficient perturbation in (17) is small before projecting its fermion rows. There is then no \(32f\) row charge: one may replace \(59f\) by \(27f\) in (24). For the fast-only operator, the corresponding bounds are \(R\le\min\{d_h,2r_0+32f\}\) with an unrestricted buffer, and \(R\le\min\{d_h,2r_0\}\) when the whole background is small.

## Radius and original domain

Assume, for \(D\ge1\), that the original physical coordinate domain and background obey

\[
\Omega\subset\{q\in S:|q|^2\le C_0N^2D^2\},
\qquad
|A|_{\mathrm{HS}}^2\le C_0ND^2.
\tag{25}
\]

The fixed finite sum of gamma contractions in the multiplier and the trace-metric Casimir identity
\(\|\operatorname{ad}A_I\|_{\mathrm{HS}}^2=2N\|A_I\|_{\mathrm{HS}}^2\)
imply

\[
\boxed{
\|\mathsf B_{v,A}\|_{\mathrm{HS}}^2
\le C N|A|_{\mathrm{HS}}^2
\le C N^2D^2.
}
\tag{26}
\]

Restriction to \(S\) can only decrease this Hilbert–Schmidt norm. Equation (26) includes arbitrarily concentrated buffer fields subject to the ambient radius budget. It does not insert an operator-norm estimate of order \(\sqrt N D\) into every soft mode.

Apply the rectangular domain lemma to (13), with \(\kappa=1\), the hard product (24), and scalar regulator \(a=(1+D^2)^{-1}\). Its essential mixed-coefficient estimate is

\[
2\sum_{j=1}^{d}\omega_j(a)^{-1}
\le\operatorname{Tr}G_a^{-1}
\le d+\frac d a+\frac{\|\mathsf B_{v,A}\|_{\mathrm{HS}}^2}{a}.
\tag{27}
\]

Jensen's inequality on just the \(R\) soft factors gives a contribution bounded by

\[
C R+R\log\!\left(1+\frac{C N^2(1+D^2)^2}{\beta R}\right)
\le C_\beta N^2+C_\beta R\log(\mathrm e+D).
\tag{28}
\]

The last step uses \(R\log(1+N^2/R)\le CN^2\). The regulator costs at most \(C_\beta N^2\) on (25). These are the two places where a maximum-gap or maximum-buffer estimate would have produced an unnecessary logarithm of \(N\).

For \(\beta\) in a fixed compact positive interval, with \(\beta\rho\ge b_0\), equations (21), (24)–(28) prove (1). The same conclusion holds for the fast-only Dirichlet operator under the corresponding restricted domain.

## Fermion multiplicity and vacuum energy

For a real coefficient \(C:\mathbb R^{2d}\to\mathbb R^{2s}\), the nonzero frequencies of \(CJC^{\mathsf T}\) equal those of the bosonic quadratic form \(C^{\mathsf T}C\). Retain \(d\) bosonic frequency parameters \(\nu_j\), padded by zeros. The regulated full trace has the exact form

\[
2^{s-d}
\exp\!\left[-\frac\beta2\sum_{j=1}^{d}
(\omega_j(a)-\nu_j)\right]
\prod_{j=1}^{d}
\frac{1+e^{-\beta\nu_j}}
{1-e^{-\beta\omega_j(a)}}.
\tag{29}
\]

Here \(\omega_j(a)\ge\nu_j\), so the displayed ground shift is nonnegative. No scalar zero-point debt is introduced.

For the fast-only plane, \(s-d_h=8f\), and the extra fermion multiplicity is exactly \(2^{8f}\). For the full partial slice, \(s-d=-f\). The formal factor \(2^{-f}\) in (29) is compensated by at least \(f\) padded zero-frequency numerators; it is not a fractional physical multiplicity. In the latter case, at least \(f\) soft frequencies are structurally unavoidable. The rectangular domain lemma covers both cases.

## Constant background

The same bound holds after replacing (13) by

\[
\mathcal Q_{v,A,c}
=\theta^{\mathsf T}
\bigl(\mathsf A_{v,A}p+\mathsf B_{v,A}q+c\bigr),
\qquad c\in\mathbb R^{16g},
\tag{29a}
\]

with no size restriction on the constant vector \(c\). In particular, this permits the frozen background commutator term of the original supercharge.

To see this, write \(C=(\mathsf A_{v,A}\ \mathsf B_{v,A})\), and add the same physical regulator \(a|q|^2/2\). The constant \(c\) leaves the fermion frequency matrix \(CJC^{\mathsf T}\) unchanged. Completing the full-space bosonic quadratic by a Weyl displacement leaves the nonnegative scalar

\[
\delta_a(c)=\frac12\left[
|c|^2-c^{\mathsf T}C G_a^{-1}C^{\mathsf T}c
\right]\ge0.
\tag{29b}
\]

Indeed, \(2\delta_a(c)\) is the minimum over real phase-space vectors \((p,q)\) of \(|C(p,q)+c|^2+a|q|^2\). The affine regulated heat trace is therefore \(e^{-\beta\delta_a(c)}\) times (29), and is bounded by the centered regulated trace.

The original bounded domain is enlarged only after paying the same regulator cost as before. The Weyl displacement is performed on full space, so no bound on the displacement or on a translated physical domain is required. This argument applies to a constant linear-Clifford multiplier; it does not cover the cubic fermionic multiplier from Gauss' law.

## Compatible width choice and boundary

Put \(\ell=\log(\mathrm e+D)\). Taking

\[
K/\rho\le c\,\ell^{-1/(2p)},\qquad 0<p<4,
\tag{30}
\]

absorbs the perturbative term in (1). If also \(f\le C N^2/\ell\), the resulting frozen trace is bounded by \(e^{C_{\beta,p}N^2}\).

In the [nearest buffer partial gauge](nearest-buffer-partial-gauge.md) geometry, \(K\) in (5) includes both the internal cell error \(b-C\) and the retained offcell background. In that note's notation, the internal cell contribution is controlled by \(147a\,\rho\). Thus both the cell-size parameter \(a\) and the row-width parameter \(\eta\) must be \(O(\ell^{-1/(2p)})\) to obtain (30). Their factor \(a^{-9}\eta^{-2}\) in the buffer rank budget increases that budget by \(O(\ell^{11/(2p)})\). In particular, a term of the form \(\varepsilon_{\rm tube}N^2\ell^{9/2+11/\nu}\) becomes at most \(C\varepsilon_{\rm tube}N^2\ell^{9/2+11/\nu+11/(2p)}\), which remains \(O(N^2/\ell)\) under polynomially small residual thinness. Here \(\varepsilon_{\rm tube}\) is distinct from the total coefficient ratio \(\varepsilon=K/\rho\) in (5). The combined choice, including the Cartan rank term and diagonal drift, is recorded in [logarithmic buffer scale](logarithmic-buffer-scale.md). This is compatibility of the numerical budgets; it does not supply the missing chart cover or a form comparison.

The exact selected Gauss principal map, the full Clifford trace, the constant background term, and the bounded-domain soft-mode cost are established here for each frozen background. The actual partial-slice Hamiltonian still contains its nonlinear multiplier, eliminated fermionic Gauss term, density, retained kinetic coupling, and changing coefficients. A selected supercharge square does not by itself yield a lower bound that retains an independent weak Laplacian. Consequently (1) is available as a frozen fiber input, not as a proof of the physical angular heat estimate or the research proposition.
