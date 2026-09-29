# Spectator horizontal Jacobian

The complete connection-horizontal derivative of the fixed-spectator normal Jacobian has a rank-uniform bound in terms of the inverse orbit-inertia trace. The proof uses an exact Schur determinant, differentiates it in a moving block frame, and retains the normal drift required by parallel transport. It bounds the scalar Jacobian contribution to the horizontal kinetic form; it does not estimate the covariant kinetic energy of a charged normal section.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The base, normal cone, and measures are those of [Fixed spectator tube](fixed-spectator-tube.md) and [Fixed spectator reach](fixed-spectator-reach.md). The inverse-inertia convention and row–column contraction are those proved and reviewed in [Spectator volume control](spectator-volume-control.md).

All equations (1)–(18), including the moving-frame derivative and kinetic coefficient, passed the [independent review](spectator-horizontal-jacobian-review.md).

## Statement

Write \(M=n+q\), \(D=A\oplus B\), \(h=\min(c(D),g)>0\), and

\[
\mathcal R(D)=\operatorname{Tr}_{\mathbb R}\Gamma_D^{-1}
=2\operatorname{Tr}_{\mathbb C}G^{-1}
+\operatorname{Tr}_{\mathfrak{su}(q)}\Gamma_B^{-1}.
\]

For \(Y\in N_D\mathcal M_B\), put \(a=\max_I\|Y_I\|_{\rm op}\). On the established cone

\[
a<\frac{\sqrt h}{48},\qquad
J(D,Y)=\det(I-S_Y)>0,
\]

the connection-horizontal gradient, measured in the induced base metric, obeys

\[
\boxed{\quad
|\nabla^h\log J|\le\frac{375}{8}\sqrt{M\mathcal R(D)},
\qquad
|\nabla^h\log J|^2\le2304M\mathcal R(D).
\quad}
\tag{1}
\]

No upper bound on \(A\) or on the ratio of orbit frequencies is assumed. The constants are deliberately loose. In particular, (1) does not attempt to reproduce the exact vanishing of this gradient at \(Y=0\).

## Tangent block

Let \(E=\operatorname{Herm}_0(M)^9\) be the real ambient space. Let \(\mathcal H\) be the space of traceless internal \(AA\) variations, with projection \(P_A\), and let \(\mathfrak m\) consist of anti-Hermitian cross generators and traceless spectator generators. At the fixed block representative define

\[
O_DK=([K,D_I])_I,\qquad
O_YK=([K,Y_I])_I,\qquad
\Gamma=O_D^*O_D,
\]

\[
U=O_D\Gamma^{-1/2},\qquad
W=O_Y\Gamma^{-1/2}.
\tag{2}
\]

The map \(U\) is an isometry onto the orbit tangent space, orthogonal to \(\mathcal H\). The lower gap implies \(\Gamma\ge hI\). The elementary commutator estimate gives

\[
\|O_YK\|^2\le36a^2\|K\|_{\rm HS}^2,
\qquad
\varepsilon:=\|W\|_{\rm op}\le\frac{6a}{\sqrt h}<\frac18.
\tag{3}
\]

Under the orthogonal tangent identification \(\mathcal H\oplus\mathfrak m\to T_D\mathcal M_B\), \((H,k)\mapsto H+Uk\), the shape operator is

\[
S_Y=
\begin{pmatrix}
0&-P_AW\\
-W^*P_A&-U^*W
\end{pmatrix}.
\tag{4}
\]

Indeed, the second fundamental form is obtained from the curves \(e^{tK}(D+tH)e^{-tK}\). Pairing its mixed term with \(Y\) gives \(-\langle O_YK,H\rangle\); pairing its orbit term gives \(-\langle O_YK,O_DL\rangle\). The operator \(O_D^*O_Y\) is symmetric when \(Y\) is normal: its antisymmetric part pairs \(Y\) with an infinitesimal unitary orbit direction, hence vanishes. This proves (4) including its symmetry.

## Schur determinant

For arbitrary nearby \(D,Y\) in the ambient space, with \(\mathfrak m\) and \(P_A\) held fixed, define the symmetric operator

\[
P(D,Y)=\Gamma+\operatorname{sym}(O_D^*O_Y)
-O_Y^*P_AO_Y,
\qquad
\operatorname{sym}T=\frac{T+T^*}{2}.
\tag{5}
\]

For an actual normal pair, the Schur complement of the identity block in \(I-S_Y\) gives the exact identity

\[
\boxed{\quad
J(D,Y)=\frac{\det_{\mathbb R}P(D,Y)}{\det_{\mathbb R}\Gamma_D}.
\quad}
\tag{6}
\]

The improved reach theorem gives \(I-S_Y\ge\tfrac12I\). Evaluate its block quadratic form on \((-P_AWk,k)\). The resulting Schur complement satisfies \(\Gamma^{-1/2}P\Gamma^{-1/2}\ge\tfrac12I\). Consequently

\[
P\ge\frac12\Gamma,\qquad
P^{-1}\le2\Gamma^{-1},\qquad
\operatorname{Tr}P^{-1}\le2\mathcal R(D).
\tag{7}
\]

Both determinants in (6) remain positive in an ambient neighborhood of the point. Thus (5) supplies a smooth local extension

\[
\widetilde\ell(D,Y)=\log\det P(D,Y)-\log\det\Gamma_D
\tag{8}
\]

of \(\log J\) from actual normal pairs. Off the normal bundle this extension is only a computational device; no geometric identity there is asserted.

## Trace-gradient estimate

The following elementary bound controls the derivatives of (8). Suppose \(P\ge\Gamma/2\), and let \(V:\mathfrak m\to E\) satisfy \(\|V\Gamma^{-1/2}\|\le v\). Consider the real linear functional on ambient Hermitian tuples

\[
\mathscr S(X)=2\operatorname{Tr}_{\mathbb R}(P^{-1}O_X^*V).
\]

Then

\[
\boxed{\quad
\|\mathscr S\|_{E^*}\le24v\sqrt{M\mathcal R(D)}.
\quad}
\tag{9}
\]

To prove it, take a real orthonormal basis \(e_l\) of \(\mathfrak m\), and put \(K_l=P^{-1/2}e_l\), \(V_l=VP^{-1/2}e_l\). Equation (7) gives \(\sum_l\|K_l\|_{\rm HS}^2\le2\mathcal R(D)\), and

\[
\sum_l|V_l\rangle\langle V_l|
=VP^{-1}V^*\le2v^2I_E.
\]

For every spatial component, frame covariance and the traceless-matrix completeness identity imply \(\sum_lV_{l,I}^2\le2v^2MI_M\). Matrix row–column Cauchy–Schwarz therefore yields

\[
\left\|\sum_l[K_l,V_l]\right\|^2
\le4\cdot9\cdot(2\mathcal R(D))\cdot(2v^2M)
=144v^2M\mathcal R(D).
\]

The functional \(\mathscr S\) is, up to sign, pairing with twice this commutator sum. This proves (9) without introducing a tangent-dimension factor.

For the special functional \(2\operatorname{Tr}(\Gamma^{-1}O_X^*O_D)\), the sharper values \(\sum_l\|K_l\|^2=\mathcal R(D)\) and frame covariance \(\le I_E\) give

\[
|\nabla_D\log\det\Gamma|\le12\sqrt{M\mathcal R(D)}.
\tag{10}
\]

## Free derivative

With \(\mathfrak m,P_A\) fixed as in (5), differentiation with respect to the first and second ambient arguments gives

\[
\begin{aligned}
d_D\log\det P[X]
&=2\operatorname{Tr}
\left(P^{-1}O_X^*(O_D+\tfrac12O_Y)\right),\\
d_Y\log\det P[Z]
&=2\operatorname{Tr}
\left(P^{-1}O_Z^*(\tfrac12O_D-P_AO_Y)\right).
\end{aligned}
\tag{11}
\]

The symmetrization in (5) justifies these identities for arbitrary ambient variations, not only variations preserving normality. Since \(U\) is an isometry and \(\|W\|\le1/8\),

\[
\|(O_D+\tfrac12O_Y)\Gamma^{-1/2}\|
\le\frac{17}{16},\qquad
\|(\tfrac12O_D-P_AO_Y)\Gamma^{-1/2}\|
\le\frac58.
\]

Equations (9)–(11) give

\[
\begin{aligned}
|\nabla_D\log\det P|&\le\frac{51}{2}\sqrt{M\mathcal R(D)},\\
|\nabla_D\widetilde\ell|&\le\frac{75}{2}\sqrt{M\mathcal R(D)},\\
|\nabla_Y\widetilde\ell|&\le15\sqrt{M\mathcal R(D)}.
\end{aligned}
\tag{12}
\]

These are norms of the full derivative functionals, rather than bounds for individual coordinates subsequently summed over an additional dimension.

## Moving block frame

Let \(\xi=H+O_DK\) be any tangent vector, with \(H=P_A\xi\). Choose the base curve

\[
D(t)=e^{tK}(D+tH)e^{-tK},
\]

and let \(Y(t)\) be normal parallel transport of \(Y\) along this curve. The Weingarten identity gives its ambient derivative

\[
Y'(0)=-S_Y\xi.
\tag{13}
\]

Conjugate both arguments back by \(e^{-tK}\). In this moving block frame the first argument is exactly \(D+tH\), so \(\mathfrak m\) and \(P_A\) remain fixed. The second argument \(\widehat Y(t)=e^{-tK}Y(t)e^{tK}\) has derivative

\[
\widehat Y'(0)=-S_Y\xi-[K,Y].
\tag{14}
\]

The inverse orbit map gives \(\|K\|_{\rm HS}\le\|\xi\|/\sqrt h\). Hence (3), \(\|S_Y\|\le1/2\), and \(\|H\|\le\|\xi\|\) imply

\[
\|\widehat Y'(0)\|
\le\left(\frac12+\varepsilon\right)\|\xi\|
\le\frac58\|\xi\|.
\tag{15}
\]

The scalar Jacobian is invariant under simultaneous conjugation. Therefore the actual connection-horizontal derivative is

\[
H_\xi\log J
=d_D\widetilde\ell[H]
+d_Y\widetilde\ell[-S_Y\xi-[K,Y]].
\tag{16}
\]

This formula retains the normal-connection drift. Omitting \([K,Y]\) would generally give an incorrect orbit derivative. Combining (12), (15), and (16) yields

\[
|H_\xi\log J|
\le\left(\frac{75}{2}+15\frac58\right)
\sqrt{M\mathcal R(D)}\,\|\xi\|
=\frac{375}{8}\sqrt{M\mathcal R(D)}\,\|\xi\|.
\]

Taking the norm of this functional proves (1).

## Horizontal kinetic consequence

Use the exact normal-tube metric and let \(\mathcal D_i\) denote the connection-horizontal derivative, including any chosen metric-compatible fermion-frame connection. The horizontal form after flattening \(J\), but retaining the induced base measure, is

\[
q_h^J[u]=\frac1{2M}\int
\left|(I-S_Y)^{-1}
\left(\mathcal Du-\tfrac12\nabla^h\log J\,u\right)\right|^2.
\tag{17}
\]

All integrals use \(d\operatorname{vol}_{\mathcal M_B}\,dY\). Define the bare connection form in this measure by

\[
q_h^0[u]=\frac1{2M}\int\sum_i\|\mathcal D_i u\|^2.
\]

Since \((I-S_Y)^{-2}\le4I\), the elementary inequality \(|v-w|^2\le2|v|^2+2|w|^2\), followed by (1), proves

\[
\boxed{\quad
q_h^J[u]\le8q_h^0[u]
+2304\int\mathcal R(D)\,\|u\|^2.
\quad}
\tag{18}
\]

Thus the scalar drift has physical cost \(O(\mathcal R(D))\), at the explicitly retained factor 8 on the bare horizontal kinetic form. No estimate on that bare form is inferred. In particular, (18) does not control the connection acting on a charged screen, and it does not remove the separate corner-density factor if that measure is subsequently flattened.

The fixed factor 8 is only a convenient choice of comparison constants. If the support satisfies the sharper bound \(\|S_Y\|\le\kappa\le1/2\), Young's inequality with any \(\delta>0\) instead gives

\[
q_h^J[u]\le
\frac{1+\delta}{(1-\kappa)^2}q_h^0[u]
+\frac{288(1+\delta^{-1})}{(1-\kappa)^2}
\int\mathcal R(D)\|u\|^2.
\]

The coefficient 288 is \(2304/8\), including the square of the half-density factor and the physical kinetic coefficient. Choosing \(\kappa=\tfrac12\), \(\delta=1\) recovers (18). Recovering a kinetic coefficient tending to one would require a supported state with \(\kappa\to0\) and enough control of the scalar cost to take \(\delta\to0\); neither requirement is asserted here. The parameter refinement was independently checked in the linked review.

The identities and comparison hold first on compactly supported smooth sections inside the injective cone, including sections valued in the complete ambient fermion space. They extend to the corresponding Dirichlet closure when the bare horizontal form and the displayed weighted \(L^2\) term are finite. A global recovery theorem still requires a compatible normal state, control of its covariant derivatives, and all interacting-energy terms.

## Finite geometric check

The self-contained script [check-spectator-horizontal.py](check-spectator-horizontal.py) constructs the actual corner and orbit tangent frames, projects random ambient vectors onto their Euclidean normal spaces, and evaluates the shape matrix directly from the second fundamental form. It compares its Jacobian with (6), then differentiates along a base curve while using the actual nearby normal projection. This independently checks the moving-frame derivative in (14) and the derivative identity (16).

Run from the repository root:

```sh
uv run research/bfss-low-temperature-energy/work/check-spectator-horizontal.py
```

The check passed for \((n,q)=(1,1),(1,2),(2,1),(2,2),(3,1)\). Maximum discrepancies were \(1.64\times10^{-14}\) for the determinant identity, \(2.95\times10^{-11}\) for the horizontal derivative, and \(1.28\times10^{-12}\) for the moving-frame normal derivative. The numerical checks support the determinant and transport conventions. The finite-dimensional determinant, frame contraction, and Weingarten arguments above are the proofs for arbitrary rank.
