# Mesoscopic screen potential

The complete multiplication part of the BFSS Hamiltonian is controlled on the same normalized full-normal cutoff state used by the mesoscopic screen. Deterministic block operator-norm support is enough: no old Gaussian moment, independence assumption, or estimate on a Gram error is needed for these terms. The original corner quartic and mass retain their exact rank factor \(M/n\), and the corner Yukawa retains coefficient one.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The pointwise state is the normalized cutoff embedding in [Mesoscopic screen cutoff](mesoscopic-screen-cutoff.md), with one common physical Gaussian precision on the complete normal fiber and one cutoff in the full normal operator norm. This note uses only its support and exact isometry properties. The block identities and fermion normalization were also checked against [Block charge recovery](block-charge-recovery.md).

The [independent full-source review](mesoscopic-screen-potential-review.md) verifies all seventeen numbered equations, the complete fermion space, the exact diagonal corner marginal, and the tube multiplication comparison.

## Block statement

Let \(1\le q\le n\), \(M=n+q\), and write a traceless physical tuple in one block frame as

\[
X_I=
\begin{pmatrix}
A_I+u_I1_n&Z_I\\
Z_I^*&C_I
\end{pmatrix},
\qquad
\operatorname{Tr}A_I=0,\qquad
u_I=-\frac{\operatorname{Tr}C_I}{n}.
\tag{1}
\]

All diagonal blocks are Hermitian. Assume, pointwise,

\[
\max_I\|Z_I\|_{\rm op}\le a,\qquad
\max_I\|C_I\|_{\rm op}\le b,\qquad
R_A^2:=\sum_I\operatorname{Tr}A_I^2\le Kn.
\tag{2}
\]

There is no independence condition between \(A,Z,C\), or any fermionic variable. Let \(V_N\), \(\mathsf M_{N,m}\), and \(F_N\) denote respectively the quartic, positive scalar mass, and Yukawa multiplication operators in the prescribed rank-\(N\) Hamiltonian. Embed \(F_n(A)\) in the complete rank-\(M\) fermion space by its action on the internal corner fermions. Then

\[
\boxed{\quad
V_M(X)\le
\frac Mn V_n(A)
+144Ma^2R_A^2
+Mq\left(72b^4+2592a^2b^2+162a^4\right).
\quad}
\tag{3}
\]

The scalar mass obeys

\[
\boxed{\quad
\mathsf M_{M,m}(X)
\le\frac Mn\mathsf M_{n,m}(A)
+9Mm^2q(a^2+b^2).
\quad}
\tag{4}
\]

On the complete physical fermion Fock space, including all corner, cross, spectator, and relative modes,

\[
\boxed{\quad
\|F_M(X)-F_n(A)\|
\le8q\sqrt n\,R_A+144Mq(a+b).
\quad}
\tag{5}
\]

Thus equations (3)–(5) are valid before taking an expectation in any state, including the exactly normalized cutoff state and arbitrary correlations with the corner.

## Quartic calculation

Put \(A'_I=A_I+u_I1_n\), let \(D_I=\operatorname{diag}(A'_I,C_I)\), and let \(Y_I\) be the off-diagonal matrix with cross block \(Z_I\). Define

\[
\mathcal R_Z=\sum_I\|Z_I\|_{\rm HS}^2,\qquad
U_{A'}=\sum_{I,J}\|A'_IZ_J\|_{\rm HS}^2,\qquad
U_C=\sum_{I,J}\|Z_IC_J\|_{\rm HS}^2.
\tag{6}
\]

Diagonal and off-diagonal commutator parts are orthogonal. Expanding the prescribed quartic, with all ordered spatial pairs, gives

\[
\begin{aligned}
V_M(D+Y)={}&V_M(A')+V_M(C)+V_M(Y)\\
&+\frac M2\sum_{I,J}
\operatorname{Re}\langle[D_I,D_J],[Y_I,Y_J]\rangle_{\rm HS}\\
&+\frac M4\sum_{I,J}
\|[D_I,Y_J]+[Y_I,D_J]\|_{\rm HS}^2.
\end{aligned}
\tag{7}
\]

This expansion is valid for general Hermitian diagonal blocks; it requires no separate center coordinate or trace assumption on those blocks.

For the upper diagonal interference, the summed trace has absolute value at most \(20U_{A'}\). To see the constant, cyclically rewrite it as, up to an overall sign,
\[
2\left\|\sum_I A'_IZ_I\right\|_{\rm HS}^2
-2\sum_{I,J}\operatorname{Re}
\langle A'_IZ_J,A'_JZ_I\rangle_{\rm HS}.
\]
The two terms have respective absolute bounds \(18U_{A'}\) and \(2U_{A'}\). The lower diagonal calculation gives \(20U_C\). The upper-right block of the last line of (7) is
\[
A'_IZ_J-A'_JZ_I+Z_IC_J-Z_JC_I.
\]
The two groups have summed squared norms at most \(4U_{A'}\) and \(4U_C\). The two-term square inequality and the factor two for an off-diagonal commutator block then bound the final line by \(4M(U_{A'}+U_C)\). Hence a convenient safe bound is

\[
V_M(X)\le
V_M(A')+V_M(C)+V_M(Y)+16M(U_{A'}+U_C).
\tag{8}
\]

The constants from the preceding calculation actually sum to \(14M\); using \(16M\) simplifies comparison with the earlier block estimate. Since scalar identities commute,
\(V_M(A')=(M/n)V_n(A)\) exactly.

The support assumptions imply

\[
\begin{aligned}
\mathcal R_Z&\le9qa^2,&
\sum_JZ_JZ_J^*&\le9a^2 1_n,&
|u_I|&\le qb/n,\\
U_{A'}&\le9a^2\left(R_A^2+\frac{9q^2b^2}{n}\right),&
U_C&\le9b^2\mathcal R_Z\le81qa^2b^2.
\end{aligned}
\tag{9}
\]

In the bound for \(U_{A'}\), the cross trace between \(A_I\) and its scalar shift vanishes. Therefore
\(16M(U_{A'}+U_C)\le144Ma^2R_A^2+2592Mqa^2b^2\), using \(q\le n\).

For each spectator commutator,
\(\|[C_I,C_J]\|_{\rm HS}\le2\sqrt q\,b^2\).
The thirty-six unordered pairs give \(V_M(C)\le72Mqb^4\).
For the cross tuple, \(\|Y_I\|_{\rm op}=\|Z_I\|_{\rm op}\le a\) and
\(\sum_I\|Y_I\|_{\rm HS}^2=2\mathcal R_Z\).
The bound
\(\|[Y_I,Y_J]\|_{\rm HS}\le2\|Y_I\|_{\rm op}\|Y_J\|_{\rm HS}\)
thus gives

\[
V_M(Y)\le18Ma^2\mathcal R_Z\le162Mqa^4.
\tag{10}
\]

Equations (8)–(10) prove (3). In particular the mixed term involving the potentially large corner matrices is controlled by \(a^2R_A^2\), not by a product of separate operator-norm and total-radius estimates.

## Mass and fermion

Trace orthogonality and (1) give the exact radius decomposition

\[
\sum_I\operatorname{Tr}X_I^2
=R_A^2+n|u|^2+\sum_I\operatorname{Tr}C_I^2+2\mathcal R_Z
\le R_A^2+18q(a^2+b^2).
\tag{11}
\]

Here \(n|u|^2\le9q^2b^2/n\le9qb^2\), while the spectator and cross contributions have bounds \(9qb^2\) and \(18qa^2\). Multiplying by \(Mm^2/2\) proves (4).

For the fermion bound, the prescribed quadratic Majorana operator with real antisymmetric one-body matrix \(h\) has norm \(\tfrac14\operatorname{tr}|ih|\). Diagonalizing a Hermitian color matrix shows that the absolute adjoint eigenvalues are its eigenvalue differences. The spin dimension is sixteen, so the triangle inequality gives the full-space pointwise estimate

\[
\|F_M(W)\|\le8M\sum_I\|W_I\|_1
\tag{12}
\]

for every Hermitian tuple \(W\), with scalar color parts harmless because their commutators vanish.

The contribution of \(\operatorname{diag}(A_I,0)\) splits exactly into \(F_n(A)\) and its action on the cross fermions. The latter one-body matrix has real dimension \(32nq\) and Hilbert–Schmidt norm squared \(32qR_A^2\). The trace-norm Cauchy inequality therefore bounds its Fock operator norm by \(8q\sqrt n\,R_A\).

For the remaining diagonal tuple \(\operatorname{diag}(u_I1_n,C_I)\), the trace norm in each species is at most \(n|u_I|+qb\le2qb\). For the cross tuple it is \(2\|Z_I\|_1\le2qa\). Applying (12), summing the nine species, and using linearity of \(F_M\) proves (5).

This proof retains every fermion mode. It neither replaces the Yukawa operator by a scalar Hamiltonian nor assumes that a Yukawa expectation vanishes by parity.

## Same normalized state

Let \(\rho_{\rm pair}\) denote the corner-plus-abstract-screen state after the chosen singlet pairing, with any remaining spectator and relative fermions retained, and require that its corner marginal is \(\rho_A\). The standard normalized Schur singlet pairing has precisely this marginal property. At each corner position \(A\), let
\(\mathcal I_A:E\to\mathcal H_{\rm normal}(A)\otimes\mathcal F_{\rm screen}\)
be the exact pointwise isometry obtained from the common-precision full normal Gaussian and the single full-normal cutoff. In particular it has the form

\[
\mathcal I_A=\chi_AJ_A\mathsf G_A^{-1/2},
\qquad
\mathsf G_A=J_A^*\chi_A^2J_A,
\qquad
\mathcal I_A^*\mathcal I_A=1_E.
\tag{13}
\]

The complete normal dimension is \(16nq+8(q^2-1)+9\), and the cutoff is imposed on \(\max_I\|Y_I^{\rm full}\|_{\rm op}\). The same precision \(M\omega\) is used in the real physical metric of all these normal coordinates. No separate trial state or changed Gaussian is introduced in the present potential estimate.

The isometry acts on the screen factor and is controlled by the corner position. On the original corner fermion factor its action is explicitly \(1_{\mathcal F_n}\otimes\mathcal I_A\); the Gram normalization is not an operator on that corner fermion factor. Thus, for example,
\((1_{\mathcal F_n}\otimes\mathcal I_A)^*(F_n(A)\otimes1)(1_{\mathcal F_n}\otimes\mathcal I_A)=F_n(A)\otimes1_E\).
For every corner multiplication operator \(B(A)\), including operators on the internal corner fermions, the diagonal corner marginal therefore satisfies

\[
\operatorname{Tr}\rho_{\rm out}B(A)
=\operatorname{Tr}\rho_{\rm pair}B(A).
\tag{14}
\]

This follows by inserting \(\mathcal I_A^*\mathcal I_A=1\) in the fiber trace of the diagonal position density. It does not require a product state between the corner and the screen. For positive unbounded multiplication operators use bounded truncations; the fermionic term is controlled by the displayed finite radial bound.

The usual tube half-density factors and the unitary color-orbit lift preserve multiplication expectations exactly. Their derivatives belong to the separate kinetic problem. Thus (14), together with the pointwise bounds (3)–(5), applies to the same normalized state after that geometric Hilbert-space embedding whenever its support lies in the injective normal cone.

## Physical spectator and scale

Take the fixed spectator base to be a scaled traceless bounded expander, with a scalar translation \(t\) and its required trace compensation:
\[
D_{AA,I}=A_I-\frac qM t_I1_n,\qquad
D_{BB,I}=\Lambda B_I+\frac nM t_I1_q,
\qquad
\|B_I\|_{\rm op}\le B_0,\quad |t|\le T_0\Lambda.
\]
A full normal vector has scalar \(AA\) block. On the common cutoff \(\max_I\|Y_I^{\rm full}\|_{\rm op}\le a\), its bottom block gives

\[
C_I=\Lambda B_I+\frac nM t_I1_q+Y_{BB,I},
\qquad
b=(B_0+T_0)\Lambda+a.
\tag{15}
\]

Its top scalar is exactly the one in (1), by total tracelessness. Thus \(C\) includes the physical spectator, translation, and normal spectator/relative components; none of them has been omitted from (3)–(5). Gauge conjugation does not change the full multiplication energy, so it suffices to prove these estimates in this block frame.

For an input corner with
\(\operatorname{Tr}\rho_AH_{n,m}\le E_0n^2\) and the radial support (2), equation (12) gives
\(\|F_n(A)\|\le24\sqrt K\,n^2\).
Since \(T_n\ge0\), the positive corner multiplication energy has expectation at most
\((E_0+24\sqrt K)n^2\).
Writing \(\mathcal U_N=V_N+\mathsf M_{N,m}+F_N\), equations (3)–(5) and (14) imply the explicit expectation comparison

\[
\begin{aligned}
\langle\mathcal U_M\rangle_{\rm out}
\le{}&\langle\mathcal U_n\rangle_{\rho_A}
+(E_0+24\sqrt K)nq
+144K Mna^2\\
&+Mq\left(72b^4+2592a^2b^2+162a^4
+9m^2(a^2+b^2)+144(a+b)\right)
+8\sqrt K\,nq.
\end{aligned}
\tag{16}
\]

The comparison concerns the multiplication part only; it does not insert an unproved bound on the output kinetic energy.

For \(\Lambda\ge1\), \(0<\kappa\le1\), and an available tube radius
\(a^2\le C_0\kappa^2\Lambda^2q/n\), one has \(a\le C\Lambda\) and \(b\le C\Lambda\). The entire allowance in (16) is consequently bounded by

\[
C_{m,K,E_0,B_0,T_0,C_0}\,\Lambda^4 nq.
\tag{17}
\]

This holds for any \(q\le n\). In the mesoscopic regime \(q^2\le A_0n\), fixed \(A_0,\Lambda,\kappa\) therefore gives an \(o(n^2)\) multiplication-energy cost. More generally, the normalized bound is \(C\Lambda^4q/n\). All dependence on the state has been retained through the exact corner marginal and the specified input energy/radial bounds.

## Scope

The exact normalized common-precision cutoff state satisfies every hypothesis used here once its support and pointwise isometry are supplied. The complete quartic, scalar mass, and Yukawa terms then have the controlled comparison (16), including arbitrary corner-screen correlations and the full physical fermion space.

The remaining work is kinetic: the derivative of the moving screen and its common Gram, the normal connection and charged orbit action, the tube metric and measure, and a coefficient approaching one on the original corner kinetic form must be controlled on that same state. No rank limit, full energy recovery, or low-temperature asymptotic is inferred from the multiplication estimate.
