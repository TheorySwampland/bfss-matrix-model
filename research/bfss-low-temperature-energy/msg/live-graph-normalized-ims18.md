# Normalized Haar IMS and physical domain closure

This note supplies a finite-rank closure lemma for the [physical closure task](live-graph-physical-closure-task18.md). It uses the actual chart and full-singlet isometry of the [physical slice result](../work/sparse-root-graph-slice.md). The [entry](../ENTRY.md) and [problem](../input/problem.md) were read. No frozen source is changed.

The normalized Haar cutoff gives an exact IMS cost. Applying the physical gradient projection after this localization, then treating the actual finite-angle Jacobian before integrating out the angle, gives a scalar kinetic allowance with fast coefficient exactly one. This proves the zero-extended cap-domain inclusion for a concrete nonempty invariant domain at each fixed rank. The constants below are state-independent and finite, but their required large-rank scale is not established.

## Domain and isometry

Let the actual chart be a diffeomorphism

\[
\Phi:\mathcal K\times\mathcal Q\longrightarrow U,
\qquad
\Phi(K,q)=\operatorname{Ad}_{g(K)}X(q),
\qquad
dX=j(K,q)\,dK\,dq,
\tag{1}
\]

with smooth positive \(j\). The open slice domain \(\mathcal Q\) lies inside the actual total moving cap. Choose a real nonnegative, nonzero \(\chi_0\in C_c^\infty(U)\), extended by zero to the ambient configuration space. With normalized Haar measure on the full group \(G=SU(N)\), set

\[
a(X)=\int_G\chi_0(\operatorname{Ad}_hX)^2\,dh,
\qquad
0<\delta<\max a,
\qquad
\Omega_\delta=\{X:a(X)>\delta\}.
\tag{2}
\]

The set \(\Omega_\delta\) is nonempty, bounded, open and invariant. Its closure is compact. The normalized physical Dirichlet space is the full singlet subspace of \(H_0^1(\Omega_\delta)\) with the complete Clifford module; the invariant compact smooth core is dense by Haar averaging. There are nonzero core states: multiply the invariant adjoint Fock vacuum by a nonzero smooth function of \(a\), supported in \((\delta,\max a]\).

This is also the original localization construction with a concrete admissible cutoff. Choose a smooth nonnegative scalar \(\theta\) that vanishes on \(( -\infty,\delta]\) and is positive on \((\delta,\infty)\), and use \(\chi=\chi_0\theta(a)\). Then

\[
\overline{\chi^2}=a\theta(a)^2,
\qquad
\frac{\chi^2}{\overline{\chi^2}}=\frac{\chi_0^2}{a}
\quad\text{on }\Omega_\delta.
\tag{3}
\]

Thus \(\theta\) cancels before differentiation. Write \(f(q)=\Psi(X(q))\) for a physical smooth core vector, with its physical zero extension understood, and put

\[
g(K,q)=\frac{\chi_0(\Phi(K,q))\sqrt{j(K,q)}}{\sqrt{a(X(q))}},
\qquad
W(q)=\int_{\mathcal K}g(K,q)^2\,dK,
\qquad
u(q)=\sqrt{W(q)}f(q).
\tag{4}
\]

Only points with \(a>\delta\) and the support of \(f\) matter in (4); extend the products by zero elsewhere. Haar invariance and full singlet equivariance give the exact isometry

\[
\int_{\mathcal Q}|u(q)|^2\,dq
=\int_{\mathcal K\times\mathcal Q}|g(K,q)f(q)|^2\,dK\,dq
=\int_{\Omega_\delta}|\Psi(X)|^2\,dX.
\tag{5}
\]

The target image retains every actual stabilizer and chart-return condition. No graph subgroup is introduced.

## Exact normalized IMS identity

For \(X\in\Omega_\delta\), define

\[
w_h(X)=\frac{\chi_0(\operatorname{Ad}_hX)}{\sqrt{a(X)}},
\qquad
b(X)=\int_G|\nabla(\chi_0\circ\operatorname{Ad}_h)(X)|^2\,dh.
\tag{6}
\]

Since \(\int_Gw_h^2\,dh=1\), differentiating gives \(\int_Gw_h\nabla w_h\,dh=0\). Consequently, for an arbitrary vector-valued smooth \(\Psi\),

\[
\int_G|\nabla(w_h\Psi)|^2\,dh
=|\nabla\Psi|^2+I_\chi(X)|\Psi|^2,
\qquad
I_\chi=\frac ba-\frac{|\nabla a|^2}{4a^2}
=\int_G|\nabla w_h|^2\,dh\ge0.
\tag{7}
\]

For a singlet, change variables \(X\mapsto\operatorname{Ad}_hX\) and use the constant unitary fermion matrix \(R(h)\). The integral of the left summand in (7) is independent of \(h\). Thus, with \(s=\chi_0/\sqrt a\) and \(T[\Psi]=(2N)^{-1}\int|\nabla\Psi|^2\),

\[
T[s\Psi]
=T[\Psi]+\frac1{2N}\int_{\Omega_\delta}I_\chi|\Psi|^2,
\qquad
0\le I_\chi\le\frac{C_1^2}{\delta},
\qquad
C_1=\|\nabla\chi_0\|_{L^\infty}.
\tag{8}
\]

The physical core support stays a positive distance from \(\partial\Omega_\delta\), so \(s\Psi\) extends smoothly by zero. The expression \(T[s\Psi]\) is the ambient kinetic form of this localized vector; it is not claimed to be a singlet vector. Equation (8) pays the entire Haar-normalization derivative exactly, including its favorable negative square.

## Jacobian and angle contraction

In a smooth orthonormal normal frame, use the scalar differential fields

\[
D_a=\partial_{B_a}-(\omega_a(B)y)\cdot\nabla_y,
\qquad \omega_a^*=-\omega_a,
\qquad
E_\mu=\partial_{y_\mu}.
\tag{9}
\]

Each field has zero divergence for \(dq=dB\,dy\). If the chart has uniform fast gap \(r>0\) and cap \(\tau\), set the constant \(c=(1+4\tau^2/r^2)^{-1}\). Write

\[
\mathscr E[z]
=\int_{\mathcal Q}\left(c\sum_a|D_az|^2+\sum_\mu|E_\mu z|^2\right)dq.
\tag{10}
\]

The fixed-angle rotated pullback of \(s\Psi\) is
\(F(K,q)=s(\Phi(K,q))f(q)\). The physical gradient projection from the slice theorem applies to this generally angle-dependent vector. Its pointwise proof fixes \(K\), so it never deletes an orbital derivative from an exact identity. It gives

\[
T[s\Psi]\ge\frac1{2N}\int j(K,q)
\left(c\sum_a|D_aF|^2+\sum_\mu|E_\mu F|^2\right)dK\,dq.
\tag{11}
\]

Let \(\ell=\log j\), put \(v=\sqrt jF=gf\), and define the actual finite-angle scalar

\[
J_j(K,q)
=c\sum_a\left(\frac12D_a^2\ell+\frac14(D_a\ell)^2\right)
+\sum_\mu\left(\frac12E_\mu^2\ell+\frac14(E_\mu\ell)^2\right).
\tag{12}
\]

Integration by parts in \(q\), using zero divergence and compact support strictly inside the chart, yields

\[
\int j\left(c\sum_a|D_aF|^2+\sum_\mu|E_\mu F|^2\right)dK\,dq
=\int_{\mathcal K}\mathscr E[v(K,\cdot)]\,dK
+\int J_j|v|^2\,dK\,dq.
\tag{13}
\]

There is no integration by parts in the angle. In particular, (12) uses \(j(K,q)\), not its zero-angle value. The positive square in (12) is retained.

Define

\[
\Lambda_j
=\sup_{\Phi^{-1}(\operatorname{supp}\chi_0)}[-J_j]_+<\infty.
\tag{14}
\]

Finiteness follows because the displayed inverse image is a compact subset of the actual smooth chart. To remove the auxiliary angle without an extra trace factor, contract before enlarging the comparison domain. If \(G(q)=\|g(\cdot,q)\|_{L^2(\mathcal K)}\), then on \(G>0\) write \(e=g/G\). Since \(e\) is real and \(\|e\|=1\), every field \(L\) among (9) satisfies

\[
\int_{\mathcal K}|L(gf)|^2\,dK
=|L(Gf)|^2+|Gf|^2\int_{\mathcal K}|Le|^2\,dK
\ge|L(Gf)|^2.
\tag{15}
\]

The inequality extends across \(G=0\) by Hilbert-norm Sobolev differentiation, or by regularizing \(G\) and passing to the limit. Therefore \(u=Gf\) has a compactly supported \(H^1\) zero extension inside the actual total cap and

\[
\mathscr E[u]\le\int_{\mathcal K}\mathscr E[v(K,\cdot)]\,dK.
\tag{16}
\]

Simply retaining an unrestricted \(L^2(\mathcal K)\) factor with no angle kinetic energy would instead give infinite ordinary heat trace. Formula (16) avoids that enlargement. It does not assert that angle retention alone cancels the scalar density drift.

## Closed physical comparison

Combining (5), (8), and (11)–(16) gives the core inequality

\[
\boxed{
T[\Psi]\ge\frac1{2N}\mathscr E[u]
-\frac{C_1^2/\delta+\Lambda_j}{2N}\|\Psi\|^2,
\qquad
u=\sqrt Wf.
}
\tag{17}
\]

The fast coefficient is exactly one. No Young inequality or fractional fast kinetic loss has been used.

Take the closed, zero-extended moving-cap sum form consisting of the normal-connection base kinetic and the actual fiber Dirichlet kinetic. A compactly supported \(H^1\) section strictly inside the open total cap belongs to this sum domain by local smooth approximation. Equation (16) proves this inclusion for the physical smooth core, and (17) proves continuity from the physical kinetic form norm to the closed sum-form norm. Applying (17) to the difference of two core vectors, using the isometry (5), and invoking completeness proves

\[
V\bigl(H_0^1(\Omega_\delta)\cap\mathscr H_{\rm sing}\bigr)
\subset D(\mathscr E_{\rm sum}),
\qquad
V\Psi=u,
\tag{18}
\]

and (17) holds throughout the physical Dirichlet kinetic form domain. This is an actual closed-domain inclusion, rather than an inclusion into only a maximal weighted Sobolev space. On the bounded physical domain every original polynomial matrix potential is bounded, so the physical Hamiltonian form norm differs from this kinetic form norm only by an equivalent scalar shift.

For any actual gauge-covariant multiplication potential \(\mathcal V\), the same normalization gives the exact expectation

\[
\int_{\Omega_\delta}\langle\Psi,\mathcal V\Psi\rangle\,dX
=\int_{\mathcal Q}\langle u(q),\mathcal V(X(q))u(q)\rangle\,dq.
\tag{19}
\]

Thus (17) may be combined with the original multiplication potential. It does not turn a coherent differential-form comparison into a pointwise potential inequality. Such a comparison still must be transported or applied before localization with all its terms retained.

The remaining quantitative target for this route is a choice of cutoff and chart for which \((C_1^2/\delta+\Lambda_j)/(2N)=O(N^2/r^2)\), or another allowance whose normalization by \(N^2\) vanishes in the required order. Compactness alone does not establish it. Bounds for only the zero-angle determinant do not establish \(\Lambda_j\); the actual finite-angle factor must be controlled. No rank-uniform physical heat estimate, global cover or thermal-limit conclusion is asserted here.

## Independent check

An independent checker read all nineteen displays and the surrounding claims. The normalized IMS identity, half-density sign, divergence of the moving-normal field, angle contraction, physical support, actual finite-angle determinant, potential covariance, and passage to the closed moving-cap sum domain all pass. No correction was required. The absence of a proved rank-uniform scalar allowance remains explicit.
