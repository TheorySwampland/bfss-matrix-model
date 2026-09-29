# Global normal-tube injectivity

The regular normal addition map is globally injective on a fixed, rank-independent operator-norm cone. More strongly, its commuting base is the unique global nearest commuting tuple, including among tuples with joint-eigenvalue collisions. The proof uses an operator-norm Schur multiplier estimate and an exact commutator identity; it does not infer global injectivity from the local shape bound.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [normal-tube form](normal-tube-lift.md), [horizontal Jacobian bound](horizontal-jacobian-bound.md), and [regular-tube heat theorem](regular-tube-heat.md) were read. This note supplies the injectivity hypothesis of those sources on a smaller explicit cone. It does not supply a cover of the physical configuration space or control the collision region.

## Statement

Let \(\mathcal K_N\) be the closed set of commuting nine-tuples of traceless Hermitian \(N\times N\) matrices, and let \(\mathcal M_N\subset\mathcal K_N\) be its regular stratum. Use the ambient real Hilbert norm

\[
|X|^2=\sum_{I=1}^9\operatorname{Tr}X_I^2.
\]

For \(C\in\mathcal M_N\), write \(d_a\in\mathbb R^9\) for its distinct joint eigenvalues and put

\[
\rho(C)=\min_{a\ne b}|d_a-d_b|,
\qquad a(Y)=\max_I\|Y_I\|_{\rm op},
\qquad \varepsilon_*=2^{-17}.
\tag{1}
\]

Define the open normal-bundle cone

\[
\mathscr U_*=
\{(C,Y):C\in\mathcal M_N,\ Y\in N_C\mathcal M_N,
\ a(Y)<\varepsilon_*\rho(C)\}.
\tag{2}
\]

For every \((C,Y)\in\mathscr U_*\) and every \(C'\in\mathcal K_N\),

\[
\boxed{
|C+Y-C'|^2
\ge |Y|^2+\frac12|C'-C|^2.
}
\tag{3}
\]

Consequently \(C\) is the unique global nearest point in \(\mathcal K_N\) to \(X=C+Y\). The map

\[
\Phi:\mathscr U_*\longrightarrow\mathcal E_N,
\qquad \Phi(C,Y)=C+Y,
\tag{4}
\]

is a diffeomorphism onto an open gauge-invariant region \(\Omega_*\). This is a statement about the actual commuting tuple \(C\), so the torus and Weyl redundancies of diagonal coordinates are identified exactly. The nearest-point map \(\pi(X)=C\) on \(\Omega_*\) obeys the global estimate

\[
\boxed{|\pi(X)-\pi(X')|\le2|X-X'|.}
\tag{5}
\]

All constants are independent of \(N\), the background amplitude, and ratios of root frequencies.

## Schur multiplier estimate

For distinct points \(d_1,\ldots,d_N\in\mathbb R^p\) separated by at least \(\rho>0\), put \(z_{ab}=d_a-d_b\). Define entrywise multipliers with diagonal value zero by

\[
(\mathsf R_I A)_{ab}
=\frac{z_{ab,I}}{|z_{ab}|^2}A_{ab},\quad a\ne b.
\]

For every complex matrix \(A\),

\[
\|\mathsf R_I A\|_{\rm op}
\le\frac{C_p}{\rho}\|A\|_{\rm op},
\qquad
C_p=\frac2{\sqrt\pi}+\frac{A_p}{e},
\]

\[
A_p^2=
\sum_{k=1}^{\infty}(k+1)^2(2k+3)^p
e^{-2(k^2-1)}.
\tag{6}
\]

Here \(p\) is fixed; in particular,

\[
C_9<2048.
\tag{7}
\]

To prove (6), integrate the identity

\[
\frac{z_I}{|z|^2}
=\int_0^\infty z_Ie^{-t|z|^2}\,dt,
\qquad z\ne0.
\tag{8}
\]

Let \(\mathsf K_{I,t}\) be the Schur multiplier with entries \(z_{ab,I}e^{-t|z_{ab}|^2}\), again zero on the diagonal. If \(\xi\) is a centered real Gaussian vector of covariance \(2t\,1_p\), then

\[
z_Ie^{-t|z|^2}
=\frac1{2it}\mathbb E\bigl[\xi_Ie^{i\xi\cdot z}\bigr].
\]

Entrywise multiplication by \(e^{i\xi\cdot(d_a-d_b)}\) is conjugation by a diagonal unitary. Thus

\[
\|\mathsf K_{I,t}\|_{{\rm op}\to{\rm op}}
\le\frac{\mathbb E|\xi_I|}{2t}
=\frac1{\sqrt{\pi t}}.
\tag{9}
\]

For large \(t\), use separation. Fix \(a\). Disjoint balls of radius \(\rho/2\) centered at points in the shell \(k\rho\le|d_b-d_a|<(k+1)\rho\) fit inside the ball centered at \(d_a\) of radius \((k+3/2)\rho\). The shell therefore contains at most \((2k+3)^p\) points. With \(u=t\rho^2\ge1\),

\[
\begin{aligned}
\sum_b|z_{ab,I}e^{-t|z_{ab}|^2}|^2
&\le\rho^2\sum_{k\ge1}(k+1)^2(2k+3)^p e^{-2uk^2}\\
&\le\rho^2e^{-2u}A_p^2.
\end{aligned}
\tag{10}
\]

For any scalar matrix \(K=(K_{ab})\), its Schur multiplier has operator norm at most \(\max_a(\sum_b|K_{ab}|^2)^{1/2}\). Indeed, factor \(K_{ab}=\langle v_a,e_b\rangle\) with \(v_a=(\overline{K_{ab}})_b\); the multiplier is \(V^*(A\otimes1)W\), where \(Ve_a=e_a\otimes v_a\) and \(We_b=e_b\otimes e_b\). This also proves the same bound for matrix amplifications. Equation (10) consequently gives

\[
\|\mathsf K_{I,t}\|_{{\rm op}\to{\rm op}}
\le\rho A_pe^{-t\rho^2},
\qquad t\ge\rho^{-2}.
\tag{11}
\]

Integrating (9) from zero to \(\rho^{-2}\) and (11) thereafter proves (6). The norm majorants are integrable, so the integral representation causes no convergence problem.

For an elementary explicit check of (7), let \(T_k=(k+1)^2(2k+3)^9e^{-2(k^2-1)}\). For \(k\ge2\),

\[
\frac{T_{k+1}}{T_k}
\le(4/3)^{11}e^{-10}<\frac1{32},
\]

because \((4/3)^{11}<32\) and \(e>2\). Hence

\[
A_9^2
<4\cdot5^9+\frac{32}{31}\frac{9\cdot7^9}{64}
<4096^2.
\]

Since \(e>5/2\) and \(\pi>1\), this gives \(C_9<2+(2/5)4096<2048\). The much smaller numerical value \(C_9\approx1087.05446\) is not used in the theorem.

## Global normal-chord identity

Diagonalize \(C=D\), retaining the notation \(z_{ab}=d_a-d_b\). A normal tuple \(Y\) has zero diagonal and satisfies

\[
\sum_Iz_{ab,I}Y_{I,ab}=0
\quad(a\ne b).
\tag{12}
\]

For any Hermitian tuple \(H\), define the antisymmetric commutator array, indexed by \(I<J\),

\[
(L_DH)_{IJ}=[D_I,H_J]-[D_J,H_I].
\]

Let \(\Omega^{-2}\) mean entrywise division by \(|z_{ab}|^2\) off the diagonal, with diagonal value zero, applied to each tuple component. The elementary vector identity

\[
L_D^*L_DY=\Omega^2Y
\]

on the normal space follows root by root from (12). All tuple and commutator-array inner products here are real Hilbert–Schmidt inner products, the latter summed over unordered pairs \(I<J\).

Set

\[
A_{IJ}=(L_D\Omega^{-2}Y)_{IJ}
=\mathsf R_IY_J-\mathsf R_JY_I.
\tag{13}
\]

Then \(L_D^*A=Y\), and (6) gives \(\|A_{IJ}\|_{\rm op}\le2C_9a(Y)/\rho\).

Now let \(C'\) be any commuting Hermitian tuple, with no regularity assumption, and put \(\delta=C'-D\). The exact expansion of \([C'_I,C'_J]=0\) gives

\[
(L_D\delta)_{IJ}=-[\delta_I,\delta_J].
\]

Therefore

\[
\langle Y,\delta\rangle
=-\sum_{I<J}\operatorname{Re}\operatorname{Tr}
A_{IJ}^*[\delta_I,\delta_J].
\tag{14}
\]

The trace-norm inequality \(\|[R,S]\|_1\le2\|R\|_{\rm HS}\|S\|_{\rm HS}\), followed by Cauchy–Schwarz over the nine spatial components, yields

\[
\begin{aligned}
|\langle Y,C'-C\rangle|
&\le\frac{4C_9a(Y)}\rho
\sum_{I<J}\|\delta_I\|_{\rm HS}\|\delta_J\|_{\rm HS}\\
&\le\frac{16C_9a(Y)}\rho\,|C'-C|^2.
\end{aligned}
\tag{15}
\]

The second line uses \(\sum_{I<J}x_Ix_J\le4\sum_Ix_I^2\). Neither closeness nor a matching of the eigenvalues of \(C'\) has been assumed.

## Nearest point and smooth inverse

With \(K_9=16C_9<32768\), equation (15) implies the general bound

\[
|C+Y-C'|^2
\ge |Y|^2+
\left(1-\frac{2K_9a(Y)}{\rho(C)}\right)|C'-C|^2.
\tag{16}
\]

On (2), \(2K_9a(Y)/\rho(C)<1/2\), proving (3). Since \(C\) itself is a commuting candidate, (3) proves existence and uniqueness of the global nearest point without any compactness argument. In fact, (16) proves injectivity for every cone \(a(Y)<\varepsilon\rho(C)\) with \(\varepsilon\le1/(32C_9)\); the smaller choice (1) provides the uniform quantitative margin.

If \(X=C+Y\) and \(X'=C'+Y'\) both lie in \(\Omega_*\), apply (15) at both bases to obtain

\[
\begin{aligned}
\langle X-X',C-C'\rangle
&\ge\left(1-
K_9\frac{a(Y)}{\rho(C)}-
K_9\frac{a(Y')}{\rho(C')}\right)|C-C'|^2\\
&\ge\frac12|C-C'|^2.
\end{aligned}
\tag{17}
\]

Cauchy–Schwarz proves (5), and uniqueness of the nearest point proves global injectivity of \(\Phi\).

The [shape estimate](normal-tube-lift.md#independent-constants-check) gives \(\|S_Y\|\le10a(Y)/\rho(C)<10\varepsilon_*<1\). The exact normal-bundle differential is therefore nonsingular on (2). Thus \(\Phi\) is a local diffeomorphism everywhere. A globally injective local diffeomorphism is a diffeomorphism onto its open image. Gauge covariance of the normal bundle, gap, and operator norm proves invariance of that image and equivariance of its inverse. This proves (4) with all gauge and Weyl identifications respected.

## Heat consequence and scope

For every \(\rho_0>0\), the entire gauge-invariant domain

\[
\mathscr U_{*,\rho_0}
=\{(C,Y)\in\mathscr U_*:\rho(C)>\rho_0\}
\tag{18}
\]

is an injective normal domain. Because \(\varepsilon_*<1/32\), all hypotheses of the [regular-tube heat theorem](regular-tube-heat.md#statement) hold on its image and on every open invariant subdomain of it, with exactly the previously established constants. Its full singlet Dirichlet trace and the sharper fixed-mass packing bound therefore apply without an additional injectivity assumption. No chart multiplicity or injective-patch sum is needed for this region.

The cone is smaller than the earlier \(1/32\) cone. Injectivity on that larger cone is not proved here. Nor does the theorem assert that low-potential or thermally relevant configurations lie in (18). Estimates for the complementary region, collisions, and shrinking gaps remain needed for the full canonical trace and the prescribed thermal limits. The following corollary supplies an explicit cutoff into this regular cone.

## Gap and cutoff

Let \(\mathcal K_N^{\rm sing}=\mathcal K_N\setminus\mathcal M_N\) denote the commuting collision stratum. At every regular commuting tuple,

\[
\boxed{
\operatorname{dist}(C,\mathcal K_N^{\rm sing})
=\frac{\rho(C)}{\sqrt2}.
}
\tag{19}
\]

For the upper bound, replace a closest pair of joint eigenvalues by their midpoint. The trace constraint is preserved and the squared displacement is \(\rho(C)^2/2\). For the lower bound, take any \(C'\in\mathcal K_N^{\rm sing}\), and choose two orthonormal vectors in one repeated joint eigenspace with eigenvalue \(q\in\mathbb R^9\). In a joint eigenbasis of \(C\), let \(w_a\) be the diagonal entries of the projection onto these two vectors. Then \(0\le w_a\le1\), \(\sum_aw_a=2\), and

\[
|C-C'|^2\ge\sum_aw_a|d_a-q|^2.
\]

The right side is at least the sum of the two smallest values of \(|d_a-q|^2\). That sum is at least \(\rho(C)^2/2\), by the midpoint identity for those two distinct joint eigenvalues. This proves (19), including comparison with a collision tuple in an arbitrary basis.

Distance to a fixed subset is a 1-Lipschitz function. Combining (19) with (5), and writing \(Y(X)=X-\pi(X)\), gives

\[
\begin{aligned}
|\rho(\pi(X))-\rho(\pi(X'))|&\le2\sqrt2|X-X'|,\\
|Y(X)-Y(X')|&\le3|X-X'|.
\end{aligned}
\tag{20}
\]

The function \(a(Y)=\max_I\|Y_I\|_{\rm op}\) is 1-Lipschitz in the ambient Hilbert norm. Hence the ratio \(r(X)=a(Y(X))/\rho(\pi(X))\) is locally Lipschitz on \(\Omega_*\), with weak gradient bounded almost everywhere by

\[
|\nabla r(X)|
\le\frac{3+2\sqrt2\varepsilon_*}{\rho(\pi(X))}
<\frac4{\rho(\pi(X))}.
\tag{21}
\]

This yields a genuine singlet-preserving localization without chart multiplicity. Fix \(\rho_0>0\). Choose scalar Lipschitz functions \(0\le\theta,\zeta\le1\) such that \(\theta(s)=0\) for \(s\le1\), \(\theta(s)=1\) for \(s\ge2\), and \(\operatorname{Lip}\theta\le1\), while \(\zeta(s)=1\) for \(s\le1/2\), \(\zeta(s)=0\) for \(s\ge3/4\), and \(\operatorname{Lip}\zeta\le4\). Define on \(\Omega_*\)

\[
\sigma(X)=
\theta\!\left(\frac{\rho(\pi(X))}{\rho_0}\right)
\zeta\!\left(\frac{r(X)}{\varepsilon_*}\right),
\]

and extend \(\sigma\) by zero to the full physical configuration space. This extension is globally Lipschitz and gauge invariant, with

\[
|\nabla\sigma|
\le\frac{2\sqrt2+16/\varepsilon_*}{\rho_0}.
\]

To check the extension, its support has \(\rho\ge\rho_0\) and \(r\le3\varepsilon_*/4\). No bounded sequence in this support can approach the boundary of \(\Omega_*\): normality gives \(|C+Y|^2=|C|^2+|Y|^2\), so the bases remain bounded; a convergent subsequence has a regular base, a normal residual, and the same strict cone margin. Its limit remains in \(\Omega_*\). The local weak gradient bound therefore extends across the complement with no boundary jump, giving the asserted global Lipschitz bound.

Put \(\chi_1=\sin(\pi\sigma/2)\), \(\chi_0=\cos(\pi\sigma/2)\). Then \(\chi_0^2+\chi_1^2=1\), and \(\chi_1\) is supported in the injective gap-restricted cone, equals one where \(\rho\ge2\rho_0\) and \(a(Y)\le\varepsilon_*\rho/2\), and obeys the rank-uniform IMS estimate

\[
\boxed{
\frac1{2N}\sum_{j=0}^1|\nabla\chi_j|^2
\le
\frac{\pi^2}{8N\rho_0^2}
\left(2\sqrt2+\frac{16}{\varepsilon_*}\right)^2.
}
\tag{22}
\]

All nonkinetic terms of the prescribed Hamiltonian commute with these scalar cutoffs. The usual product rule on the compact core, followed by form closure, therefore gives the IMS identity with the error in (22) for the actual singlet quadratic form. For a compact-core state, the regular localized state lies in the Dirichlet form domain of the image of (18): approximate its cutoff by \((\chi_1-\delta)_+\) as \(\delta\downarrow0\), whose compact support stays inside that open image, and then use smooth form approximation. This also handles support closures touching \(\rho=\rho_0\). The construction localizes the regular-cone part at an explicit cost; it leaves the complementary localization \(\chi_0\) without a trace estimate. Collision and outside-cone control remain unresolved.
